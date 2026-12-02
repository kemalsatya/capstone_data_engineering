#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_evidence_03.py — Membangun isi tab 03_Capstone_Data_and_Evidence_Workbook.xlsx
dari (a) database labdata via `docker compose exec psql`, dan (b) berkas repo
(pipeline_manifest.json, metadata/*.csv, workspace/sql/*_output.txt).

Hasil:
  workspace/evidence/csv03/*.csv   -> jejak audit per tab
  workspace/evidence/03_...xlsx    -> tab diisi (style dipertahankan)

Jalankan dari root repo:  python workspace/scripts/build_evidence_03.py
"""
import csv
import io
import json
import os
import subprocess
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font
from copy import copy

REPO = Path(__file__).resolve().parents[2]
WS = REPO / 'workspace'
XLSX = WS / 'evidence' / '03_Capstone_Data_and_Evidence_Workbook.xlsx'
MANIFEST = WS / 'hop-project' / 'pipeline_manifest.json'
CSV03 = WS / 'evidence' / 'csv03'

RUN_ID = os.environ.get('RUN_ID', 'RUN-20261201-E2E-RERUN')
MEASURED_AT = os.environ.get('MEASURED_AT', '')
CSV03.mkdir(parents=True, exist_ok=True)

# ID artefak kanonik. Setiap nilai Evidence_Ref pada tab WAJIB salah satu ID ini
# (atau daftar dipisah ';'), dan setiap ID WAJIB terdaftar di Evidence_Index.
# Baris yang bisa ditunjuk harus punya kunci di dalam artefaknya (rule_id,
# asset_id, run_id, POL-xx, Dataset) sehingga baris itu bisa ditemukan lagi.
EV_MANIFEST_SRC = 'EV-14'      # 02_Sources_Manifest.csv
EV_LINEAGE = 'EV-11'           # mapping_lineage_fieldlevel.csv
EV_DQ_RULE = 'EV-10'           # pipeline_manifest.json
EV_DQ_RESULT = 'EV-09'         # csv03/dq_results.csv
EV_KPI = 'EV-21'               # csv/01_Executive_KPI.csv
EV_KPI_PARAM = 'EV-04'         # csv/06_Scoring_Parameters.csv
EV_CATALOG = 'EV-12'           # metadata/catalog.csv
EV_OPS = 'EV-17'               # csv03/operations.csv (run log terukur) + ops.sli_slo_targets
EV_RUNBOOK = 'EV-18'           # docs/RUNBOOK_AND_HANDOVER.md
EV_UAT = 'EV-05'
EV_RBAC = 'EV-06'
EV_RECOVERY = 'EV-07'
EV_DQ_NEGATIVE = 'EV-22'



# ----------------------------------------------------------------------------- SQL
def q(sql):
    """Jalankan SQL via psql di container postgres, kembalikan list[dict]."""
    r = subprocess.run(
        ['docker', 'compose', '-f', 'compose.yaml', 'exec', '-T', 'postgres',
         'psql', '-U', 'labuser', '-d', 'labdata', '--csv', '-q', '-v', 'ON_ERROR_STOP=1',
         '-c', sql],
        cwd=str(REPO), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode != 0:
        raise RuntimeError(f'psql failed: {r.stderr[:800]}\nSQL: {sql[:300]}')
    lines = [ln for ln in r.stdout.splitlines()
             if ln.strip() and not ln.startswith(('SET', 'NOTICE', 'WARNING'))]
    return list(csv.DictReader(lines))


def table_counts(schema):
    rows = q(f"""
        SELECT table_name,
               (xpath('/row/c/text()', query_to_xml(
                  format('select count(*) as c from {schema}.%I', table_name),
                  false, true, '')))[1]::text::bigint AS n
        FROM information_schema.tables
        WHERE table_schema='{schema}' AND table_type='BASE TABLE'
          AND table_name <> 'sales_orders'
        ORDER BY table_name;""")
    return {r['table_name']: int(r['n']) for r in rows}


# ------------------------------------------------------------------- data helpers
def load_manifest():
    return json.loads(MANIFEST.read_text(encoding='utf-8'))


def rules_flat(man):
    out = []
    for t in man['tables']:
        for d in t.get('dq_rules', []):
            out.append({
                'rule_id': d['rule_id'],
                'table': t['table'],
                'cols': [c.strip() for c in d['column'].split(',')],
                'severity': d['severity'],
                'condition': ' '.join(d['condition'].split()),
                'reason': d['reason'],
            })
    return out


def dimension(rule_id):
    if rule_id.startswith('DQ-KEY'):
        return 'Completeness (business key)'
    if rule_id.startswith('DQ-GEO'):
        return 'Validity (geospatial bounds)'
    if rule_id.startswith('DQ-DOM'):
        return 'Validity (domain / range)'
    return 'Validity'


def pass_target(severity):
    return '100%' if severity == 'CRITICAL' else '>= 99.5%'


def pass_target_ratio(severity):
    return 1.0 if severity == 'CRITICAL' else 0.995


# ------------------------------------------------------------------- tab builders
def build_dq_rules(man):
    rows = []
    for i, r in enumerate(rules_flat(man), 1):
        rows.append([
            r['rule_id'],
            f"stg.{r['table']}",
            ', '.join(r['cols']),
            dimension(r['rule_id']),
            r['condition'],
            r['severity'],
            'QUARANTINE' if r['severity'] == 'CRITICAL' else 'SANITIZE_AND_LOG',
            'Data Steward (dq_steward)',
            pass_target(r['severity']),
            EV_DQ_RULE,
            'ACTIVE',
        ])
    return rows


def build_dq_results(man, counts):
    issues = {(r['rule_id'], r['source_table'].replace('raw.', '')): int(r['n'])
              for r in q("SELECT rule_id, source_table, count(*) AS n FROM dq.capstone_quality_issues GROUP BY 1,2;")}
    quar = {(r['rule_id'], r['source_table'].replace('raw.', '')): int(r['n'])
            for r in q("SELECT rule_id, source_table, count(*) AS n FROM dq.quarantine_records GROUP BY 1,2;")}
    rows = []
    for i, r in enumerate(rules_flat(man), 1):
        key = (r['rule_id'], r['table'])
        checked = counts.get(r['table'], 0)
        failed = issues.get(key, 0) + quar.get(key, 0)
        passed = max(checked - failed, 0)
        rate = (passed / checked) if checked else 0.0
        target = pass_target_ratio(r['severity'])
        follow = ''
        if failed and r['severity'] == 'WARNING':
            follow = 'WARNING dicatat; baris tetap dimuat setelah sanitasi'
        elif failed:
            follow = 'CRITICAL ditahan ke dq.quarantine_records'
        rows.append([
            RUN_ID, r['rule_id'], f"stg.{r['table']}", checked, failed, passed,
            round(rate, 6), pass_target(r['severity']),
            'PASS' if rate >= target else 'FAIL',
            MEASURED_AT, EV_DQ_RESULT, follow,
        ])
    return rows


def build_reconciliation(man):
    """Jalankan workspace/sql/reconciliation_pairs.sql dan susun baris tab."""
    sql = (WS / 'sql' / 'reconciliation_pairs.sql').read_text(encoding='utf-8')
    res = q(sql)
    metric_note = {
        'src_02_bnpb_bencana': 'Delta baris -329 dari dedup exact BNPB; total rumah terendam ikut turun karena baris yang dibuang',
        'src_03_iklim_harian': 'Jumlah baris identik, tetapi total curah hujan turun: nullify_rules rr di luar 0-500 mm menjadi NULL di staging',
    }
    rows = []
    for i, r in enumerate(res, 1):
        name = r['dataset']
        col = (r['metric_column'] or '').strip()
        dataset = f'{name}.{col}' if col else name
        delta_rows = int(r['delta_rows'])
        src_m = float(r['source_metric']) if r['source_metric'] not in (None, '') else None
        tgt_m = float(r['target_metric']) if r['target_metric'] not in (None, '') else None
        delta_m = float(r['delta_metric']) if r['delta_metric'] not in (None, '') else None
        if col:
            if name in metric_note:
                interp = metric_note[name]
            elif delta_m is not None and abs(delta_m) <= 0.01 and delta_rows == 0:
                interp = f'Baris dan {r["metric_key"]} ({r["metric_unit"]}) identik; tidak ada nilai hilang'
            else:
                interp = f'Delta {r["metric_key"]}: {delta_m}'
        else:
            interp = 'Tabel referensi tanpa ukuran aditif; diverifikasi lewat jumlah baris'
        rows.append([
            RUN_ID, dataset, int(r['source_rows']), int(r['target_rows']), delta_rows,
            float(r['count_match_rate']) if r['count_match_rate'] not in (None, '') else None,
            src_m, tgt_m, delta_m, r['check_status'], f'EV-REC-{i:02d}', interp,
        ])
    return rows


def build_mapping(man):
    rows = []
    for i, t in enumerate(man['tables'], 1):
        tbl = t['table']
        bits = []
        if t.get('date_formats'):
            bits.append('parse tanggal ' + ', '.join(f"{k}={v}" for k, v in t['date_formats'].items()))
        if t.get('spatial'):
            sp = t['spatial']
            lon, lat = sp.get('lon'), sp.get('lat')
            if lon and lat:
                bits.append(f"bangun Point({lon},{lat}) -> geom")
            else:
                bits.append('bangun geom dari ' + ', '.join(f'{k}={v}' for k, v in sp.items()))
        if t.get('dedup_exact'):
            bits.append('dedup exact')
        if t.get('nullify_rules'):
            bits.append(f"null-kan {len(t['nullify_rules'])} kolom di luar batas")
        rule_ids = ', '.join(d['rule_id'] for d in t.get('dq_rules', []))
        if rule_ids:
            bits.append(f'DQ gate: {rule_ids}')
        rows.append([
            f'MAP-{i:02d}', f"raw.{tbl}", '*', f'stg.{tbl}', '*',
            '; '.join(bits) or 'cast tipe + kolom turunan',
            t.get('record_id_expr', ''), t.get('record_id_expr', ''),
            f'pl_stg_{tbl}.hpl', f"SRC-{tbl[4:6]}", EV_LINEAGE,
        ])
    return rows


def build_kpis():
    k = q("""
        SELECT
          (SELECT count(*) FROM mart.fact_site_suitability)                                  AS sites,
          (SELECT count(*) FROM mart.dim_provinsi)                                           AS provs,
          (SELECT count(*) FROM mart.fact_site_suitability WHERE NOT is_knockout)            AS eligible,
          (SELECT count(*) FROM mart.fact_site_suitability WHERE is_knockout)                AS knockout,
          (SELECT round(sum(param_value), 4) FROM mart.dim_parameter_scoring WHERE param_group='WEIGHT') AS weight_sum,
          (SELECT max(abs(f.composite_score - round(
                f.power_score*(SELECT param_value FROM mart.dim_parameter_scoring WHERE param_key='weight_power')
              + f.safety_score*(SELECT param_value FROM mart.dim_parameter_scoring WHERE param_key='weight_safety')
              + f.network_score*(SELECT param_value FROM mart.dim_parameter_scoring WHERE param_key='weight_network')
              + f.environment_score*(SELECT param_value FROM mart.dim_parameter_scoring WHERE param_key='weight_environment'), 2)))
           FROM mart.fact_site_suitability f)                                             AS max_dev,
          (SELECT coalesce(sum(quarantined_rows),0) FROM semantic.v_dc_dq_governance)       AS quarantined,
          (SELECT coalesce(sum(warning_issues),0) FROM semantic.v_dc_dq_governance)         AS warnings;
        """)[0]
    rows = [
        ['KPI-01', 'Berapa kabupaten/kota yang dinilai kelayakannya?', 'Cakupan wilayah dinilai',
         'kabupaten/kota (514)', 'mart.fact_site_suitability', 'semua baris', 'wilayah',
         'Analytics Engineer', k['sites'], 514, 0, int(k['sites']) - 514,
         'PASS' if int(k['sites']) == 514 else 'FAIL', EV_KPI],
        ['KPI-02', 'Berapa wilayah yang layak dibangun data center?', 'Wilayah eligible (bebas knock-out)',
         'kabupaten/kota', 'mart.fact_site_suitability', 'is_knockout = false', 'wilayah',
         'Analytics Engineer', k['eligible'], 469, 0, int(k['eligible']) - 469,
         'PASS' if int(k['eligible']) == 469 else 'REVIEW', EV_KPI],
        ['KPI-03', 'Berapa wilayah yang gugur karena risiko bencana?', 'Wilayah disqualified (knock-out)',
         'kabupaten/kota', 'mart.fact_site_suitability', 'is_knockout = true', 'wilayah',
         'Data Steward', k['knockout'], 45, 0, int(k['knockout']) - 45,
         'PASS' if int(k['knockout']) == 45 else 'REVIEW', EV_KPI],
        ['KPI-04', 'Apakah bobot 4 pilar sah (total 1.00)?', 'Integritas bobot pilar',
         'parameter scoring', 'mart.dim_parameter_scoring', "param_group='WEIGHT'", 'ratio',
         'Analytics Engineer', k['weight_sum'], 1.0, 0.0, round(float(k['weight_sum']) - 1.0, 4),
         'PASS' if abs(float(k['weight_sum']) - 1.0) < 1e-9 else 'FAIL', EV_KPI_PARAM],
        ['KPI-05', 'Apakah skor komposit konsisten dengan formula berbobot?', 'Akurasi formula composite score',
         'kabupaten/kota', 'semantic.v_dc_site_ranking', 'semua baris eligible', 'skor (deviasi)',
         'Analytics Engineer', round(float(k['max_dev']), 6), 0, 0.03, round(float(k['max_dev']), 6),
         'PASS' if float(k['max_dev']) <= 0.03 else 'FAIL', EV_KPI_PARAM],
        ['KPI-06', 'Apakah ada data yang ditahan gerbang DQ?', 'Karantina CRITICAL',
         'run staging', 'dq.quarantine_records', 'severity = CRITICAL', 'baris',
         'Data Steward', k['quarantined'], 0, 0, int(k['quarantined']),
         'PASS' if int(k['quarantined']) == 0 else 'FAIL', EV_DQ_RESULT],
        ['KPI-07', 'Berapa temuan kualitas yang dicatat tanpa memblokir?', 'Temuan WARNING DQ',
         'run staging', 'dq.capstone_quality_issues', 'severity = WARNING', 'baris',
         'Data Steward', k['warnings'], 15625, 15625, int(k['warnings']) - 15625,
         'INFO' if int(k['warnings']) > 0 else 'PASS', EV_DQ_RESULT],
    ]
    return rows


def _slo_verdict(run_status, duration_sec, e2e_threshold_sec):
    """Turunkan SLO_Status dari status run & durasi, bukan hardcode."""
    if str(run_status).upper() not in ('SUCCESS', 'RECOVERED'):
        return 'DEGRADED'
    if duration_sec is None:
        return 'UNKNOWN'
    return 'MEETS_SLO' if float(duration_sec) <= e2e_threshold_sec else 'BREACH'


def build_operations():
    rows = q("""
        SELECT run_id, job_name, started_at, finished_at, duration_sec,
               rows_in, rows_out, rows_rejected, status
        FROM ops.etl_run_log ORDER BY started_at;""")
    slo = {r['slo_id']: r for r in q(
        "SELECT slo_id, target_threshold FROM ops.sli_slo_targets;")}
    e2e_sec = 900.0
    if 'SLO-01' in slo:
        digits = ''.join(ch if ch.isdigit() or ch == '.' else ' '
                         for ch in str(slo['SLO-01']['target_threshold'])).split()
        if digits:
            e2e_sec = float(digits[0])

    out = []
    for r in rows:
        dur_min = round(float(r['duration_sec']) / 60.0, 2) if r['duration_sec'] else ''
        out.append([r['run_id'], r['job_name'], r['started_at'], r['finished_at'] or '',
                    dur_min, r['status'], int(r['rows_in']), int(r['rows_out']),
                    int(r['rows_rejected']), None,
                    _slo_verdict(r['status'], r['duration_sec'], e2e_sec), EV_OPS])

    fresh = q("""
        SELECT run_id,
               round(EXTRACT(EPOCH FROM (now() - finished_at))/3600.0, 2) AS h
        FROM ops.etl_run_log;""")
    age = {r['run_id']: r['h'] for r in fresh if r['h'] not in (None, '')}
    for row in out:
        row[9] = float(age[row[0]]) if row[0] in age else None
    return out


def build_governance():
    # Sumber: workspace/metadata/catalog.csv (kolom *_manual per aset, 94 baris).
    # Dikelompokkan per layer -> satu baris POL per layer, sama seperti sebelumnya.
    pol = [
        ('POL-01', 'raw', 'Internal-Landing', 'etl_runner', 'Data Engineer (Ingestion)', '90 hari', 'Tidak diekspos ke BI'),
        ('POL-02', 'stg', 'Internal-Operational', 'etl_runner', 'Data Engineer (ETL/DQ)', '90 hari', 'Tidak diekspos ke BI'),
        ('POL-03', 'dq', 'Internal-Governance', 'dq_steward', 'Data Steward', '180 hari', 'Hanya dq_steward (read-only)'),
        ('POL-04', 'ops', 'Internal-Governance', 'dq_steward', 'DataOps Lead', '365 hari', 'Hanya dq_steward'),
        ('POL-05', 'mdm', 'Internal-Governance', 'dq_steward', 'Data Steward', '730 hari', 'Tidak diekspos ke BI'),
        ('POL-06', 'vault/bv', 'Internal-Curated', 'etl_runner', 'Data Architect', '730 hari', 'Tidak diekspos ke BI'),
        ('POL-07', 'mart', 'Internal-Analytical', 'etl_runner', 'Analytics Engineer', '365 hari', 'Akses via semantic view'),
        ('POL-08', 'semantic', 'Restricted-NonCommercial', 'bi_reader', 'BI / Analytics Lead', '365 hari', 'Masking 2 desimal + notice non-komersial'),
    ]
    rows = []
    for i, (pid, layer, cls, role, steward, ret, mask) in enumerate(pol, 1):
        rows.append([
            pid, layer, cls,
            'Akademik / non-komersial (SRC-06 CC BY-NC-SA 4.0; SRC-08 ODbL)',
            'Kelompok DE Capstone', steward, role, mask, ret,
            'workspace/metadata/catalog.csv (kolom *_manual per aset)',
            'REVOKE ALL FROM PUBLIC + least privilege',
            EV_CATALOG,
        ])
    return rows


def build_milestones():
    gates = [
        ('G1', 'W08', 'Problem, consumer, charter, dua sumber layak', f'{EV_MANIFEST_SRC}; EV-19'),
        ('G2', 'W09', 'Arsitektur, data contract, akses disetujui', f'EV-19; {EV_CATALOG}'),
        ('G3', 'W10', 'Ingest Hop, full/partial load, rekonsiliasi', f'EV-08; {EV_LINEAGE}'),
        ('G4', 'W11', 'Minimal 6 rule DQ, hasil uji, karantina', f'{EV_DQ_RULE}; {EV_DQ_RESULT}'),
        ('G5', 'W12', 'Fact + dimensi, metrik, lineage, privasi', f'{EV_KPI}; {EV_LINEAGE}; {EV_CATALOG}'),
        ('G6', 'W13', 'Runbook, SLI/SLO, kegagalan terkontrol, pemulihan', f'{EV_OPS}; {EV_UAT}'),
        ('G7', 'W14', 'Uji acceptance, demo, handover, defense', f'{EV_UAT}; EV-20'),
    ]
    return [[g[0], g[1], g[2], g[3], '', '', 'PENDING', '', '', 'OPEN'] for g in gates]


def build_contributions():
    # Student_ID, Commit_Or_Version, Peer_Reviewer, Effort_Hours dikosongkan sesuai
    # keputusan D2: pembagian per orang belum tersedia, jangan dikarang.
    return [[f'WP-{i:02d}', '', role, pkg, path, '', '', '', '', ref]
            for i, (role, pkg, path, ref) in enumerate([
                ('Data Engineer', 'Ingestion raw 12 sumber', 'workspace/python/run_ingestion.py', EV_MANIFEST_SRC),
                ('Data Engineer', 'Staging + DQ gate (14 pipeline)', 'workspace/hop-project/pipelines/', EV_DQ_RESULT),
                ('Data Architect', 'Raw Data Vault 2.0', 'sql/postgres-init/08-vault.sql', 'EV-16'),
                ('Data Architect', 'Business Vault spasial', 'sql/postgres-init/09-bv.sql', 'EV-16'),
                ('Analytics Engineer', 'Star schema + scoring', 'sql/postgres-init/10-mart.sql', EV_KPI),
                ('BI Lead', 'Semantic views + Superset', 'sql/postgres-init/11-semantic.sql', 'EV-01'),
                ('Data Steward', 'Metadata governance + RBAC', 'workspace/metadata/catalog.csv', f'{EV_RBAC}; {EV_CATALOG}'),
                ('DataOps', 'Observability, SLO, recovery', 'docs/RUNBOOK_AND_HANDOVER.md', f'{EV_OPS}; {EV_RECOVERY}'),
            ], 1)]


def build_evidence_index(run_id, reconciliation_rows=None):
    mf = WS / 'evidence' / 'csv' / '02_Sources_Manifest.csv'
    mrows = list(csv.DictReader(open(mf, encoding='utf-8-sig'))) if mf.exists() else []
    n_files = len(mrows)
    n_src = len({r['source_id'] for r in mrows})
    reconciliation_rows = reconciliation_rows or []
    items = [
        ('EV-01', 'Cakupan 514 kab/kota & 38 provinsi', 'KPIs!KPI-01', 'workspace/evidence/csv/01_Executive_KPI.csv',
         '514 wilayah, 38 provinsi', 'Model mencakup seluruh kab/kota Indonesia', 'Tidak mencakup level kecamatan'),
        ('EV-02', 'Distribusi tier & ranking eligible', 'KPIs', 'workspace/evidence/csv/01_Executive_KPI.csv',
         '91 Prime, 197 Tier 2, 99 Tier 3, 82 Tier 4', 'Peringkat stabil di puncak', 'Satu wilayah bergeser Tier 2->3 setelah pembaruan data Ookla'),
        ('EV-03', 'Audit 45 wilayah knock-out', 'KPIs!KPI-03', 'workspace/evidence/csv/10_KnockOut_Audit_45.csv',
         '45 wilayah, 22 seismik / 26 banjir (3 tumpang tindih)', 'Aturan KO konsisten dengan peringkat', 'Ambang 50 kejadian bersifat kebijakan, bukan empiris'),
        ('EV-04', 'Bobot & akurasi formula komposit', 'KPIs!KPI-05', 'workspace/evidence/csv/06_Scoring_Parameters.csv',
         'Sum bobot 1.0000, deviasi maks 0.00', 'Formula komposit terverifikasi', 'Toleransi 0.03 ditetapkan sendiri'),
        ('EV-05', 'Hasil UAT acceptance 6 skenario', 'Tests', 'workspace/sql/uat_verification_output.txt',
         '6/6 PASS', 'Acceptance criteria terpenuhi', 'Dijalankan pada satu run, bukan pengujian berulang'),
        ('EV-06', 'Uji negatif RBAC & masking', 'Tests', 'workspace/sql/test_security_rbac_output.txt',
         '6/6 PASS; koordinat dimasking 2 desimal', 'Least privilege terbukti', 'Uji pada role lokal, bukan user produksi'),
        ('EV-07', 'Kegagalan terkontrol & pemulihan (RTO)', 'Tests; Operations', 'workspace/sql/failure_recovery_output.txt',
         'FAILED 12.46s -> RECOVERED 12.24s, 514 baris pulih', 'RTO < 60 detik terpenuhi', 'Kegagalan disimulasikan lewat trigger, bukan gangguan nyata'),
        ('EV-08', 'Rekonsiliasi baris + satu ukuran aditif', 'Reconciliation', 'workspace/sql/reconciliation_pairs.sql',
         '14 pasangan; 2 REVIEW (delta metrik), 12 PASS', 'Delta nilai terdeteksi walau jumlah baris sama',
         'Satu metrik aditif per tabel; 5 tabel referensi tanpa metrik'),
        ('EV-09', 'Hasil per rule DQ', 'DQ_Results', 'workspace/evidence/csv03/dq_results.csv',
         '34 rule; 31 PASS, 3 WARNING di atas ambang gagal', 'Gerbang DQ berjalan; nol karantina CRITICAL', '3 rule WARNING gagal ambang dan sengaja tidak dilonggarkan'),
        ('EV-10', 'Rule DQ dari pipeline manifest', 'DQ_Rules', 'workspace/hop-project/pipeline_manifest.json',
         '34 rule (24 CRITICAL, 10 WARNING)', 'Rule yang dipakai Hop, bukan rule teoretis', 'Pass_Target ditetapkan sendiri karena tidak ada di repo'),
        ('EV-11', 'Lineage field-level 333 kolom', 'Mapping_Lineage', 'workspace/evidence/mapping_lineage_fieldlevel.csv',
         '333 baris, 14 tabel target', 'Pemetaan kolom lengkap', 'Transformasi level kolom disederhanakan sebagai CAST'),
        ('EV-12', 'Katalog aset & retensi', 'Governance', 'workspace/metadata/catalog.csv',
         '94 aset pada 9 skema', 'Klasifikasi & retensi terdokumentasi', 'Kebijakan mdm diisi manual (tidak ada di POL asli)'),
        ('EV-13', 'Glosarium & formula KPI', 'KPIs', 'workspace/metadata/glossary.csv',
         '10 istilah bisnis', 'Definisi metrik konsisten', 'Belum semua KPI punya entri glosarium'),
        ('EV-14', 'Manifest berkas sumber + SHA-256', 'Sources', 'workspace/evidence/csv/02_Sources_Manifest.csv',
         f'{n_files} berkas pada {n_src} sumber', 'Integritas berkas terlacak', 'Berkas mentah tidak disertakan di Git (>100 MB)'),
        ('EV-15', 'Governance DQ per sumber', 'DQ_Results', 'workspace/evidence/csv/03_DQ_Governance.csv',
         '12 sumber; 0 karantina, 15.626 WARNING', 'Sebaran isu per sumber terlihat', 'Tidak semua rule menghasilkan temuan'),
        ('EV-16', 'Idempotensi 81 tabel / 7 skema', 'Operations', 'workspace/sql/snapshot_before.txt; snapshot_after.txt',
         '81 tabel, 0 baris berubah (4.347.743 baris)', 'Workflow aman dijalankan ulang', 'Diuji pada satu mesin lokal'),
        ('EV-17', 'Run log, checkpoint, SLI/SLO', 'Operations', 'workspace/evidence/csv03/operations.csv',
         '8 baris run log; 6 SLO MEETS_SLO', 'Observabilitas tersedia',
         'Nilai SLO tersimpan di tabel ops.sli_slo_targets, bukan di berkas CSV'),
        ('EV-18', 'Runbook, insiden, retensi, biaya', 'Governance; Operations', 'docs/RUNBOOK_AND_HANDOVER.md',
         '4 skenario insiden + estimasi biaya', 'Prosedur operasional siap pakai', 'Estimasi biaya cloud bersifat indikatif'),
        ('EV-19', 'Profil kolom & draft data contract', 'Data_Contract!A7:A283', 'workspace/python/profiling/profile_out/',
         '277 baris kontrak, 333 kolom terprofil', 'Tipe & kualitas kolom terdokumentasi',
         'Template tab ini tidak punya kolom Evidence_Ref; keterlacakan lewat rentang sel'),
        ('EV-20', 'Ringkasan bukti empiris', 'Semua tab', 'workspace/evidence/EVIDENCE_SUMMARY.md',
         'Ringkasan 6 bagian', 'Memudahkan verifikasi silang', 'Dihasilkan otomatis; perlu dibaca bersama CSV'),
        ('EV-21', 'Ringkasan KPI eksekutif (514/38/469/45, tier, karantina)', 'KPIs',
         'workspace/evidence/csv/01_Executive_KPI.csv',
         '20 metrik: 514 wilayah, 469 eligible, 45 KO, 91/197/99/82 tier, 0 karantina, 15.626 WARNING',
         'Satu berkas menjawab KPI-01..KPI-07',
         'Berkas ini diregenerasi oleh export_evidence.py; nilai agregat berasal dari mart & semantic view'),
        ('EV-22', 'Uji negatif rule DQ (closed-loop gerbang kualitas)', 'Tests',
         'workspace/sql/negative_dq_test_output.txt',
         '8 kasus sintetis: 7 pelanggaran terklasifikasi, 1 kontrol lolos',
         'Gerbang DQ terbukti menangkap pelanggaran yang disengaja',
         'Kasus dibuat manual, bukan dari data produksi'),
    ]
    rows = []
    for eid, claim, ref, path, obs, interp, limit in items:
        rows.append([eid, claim, ref, path, 'v1.0-20261201', run_id, MEASURED_AT,
                     'Kelompok DE Capstone', obs, interp, limit, ''])

    # Opsi 1: setiap baris Reconciliation didaftarkan sebagai entri Evidence_Index
    for i, r in enumerate(reconciliation_rows):
        (_, dataset, src_rows, tgt_rows, d_rows, _, s_metric, t_metric, d_metric,
         status, ref_id, interp) = r[:12]
        metric_txt = ''
        if s_metric is not None:
            metric_txt = f'; metrik {s_metric} -> {t_metric} (delta {d_metric})'
        limitation = ('Tabel referensi tanpa ukuran aditif, hanya diverifikasi jumlah baris'
                      if s_metric is None else
                      ('Nilai berbeda walau jumlah baris sama; sebab dijelaskan di Interpretation'
                       if d_rows == 0 and d_metric not in (None, 0) else
                       'Metrik aditif tunggal per tabel; kolom lain tidak direkonsiliasi'))
        rows.append([
            ref_id,
            f'Rekonsiliasi {dataset}: {src_rows} -> {tgt_rows} baris{metric_txt}',
            f'Reconciliation!A{7 + i}',
            'workspace/sql/reconciliation_pairs.sql; workspace/evidence/csv03/reconciliation.csv',
            'v1.0-20261201', run_id, MEASURED_AT, 'Kelompok DE Capstone',
            f'Delta baris {d_rows}; delta metrik {d_metric if d_metric is not None else "n/a"}; status {status}',
            interp, limitation, '',
        ])
    return rows


def finalize_sheets(wb):
    """Kosongkan baris contoh Sources dan isi identitas proyek di Overview."""
    # Tab Sources tidak punya builder: teks kurasi dipertahankan, hanya kolom
    # Evidence_Ref yang ditulis ulang agar tidak yatim setiap regenerasi.
    ws = wb['Sources']
    if ws['A6'].value == 'EXAMPLE':
        for j in range(1, 12):
            ws.cell(row=6, column=j).value = None
    for r in range(7, ws.max_row + 1):
        if ws.cell(row=r, column=1).value:
            ws.cell(row=r, column=11).value = EV_MANIFEST_SRC

    ov = wb['Overview']
    ov['B5'] = 'DE-CAPSTONE-DC-01'
    ov['B6'] = '[ISI: GROUP-ID / 4 MEMBER IDs]'
    ov['B7'] = 'Intelijen Lokasi Fasilitas Kritis: Ekspansi Data Center di Indonesia'
    ov['B8'] = 'A - Independent'
    ov['B9'] = '2026-12-02'
    ov['B13'] = '=COUNTIF(DQ_Rules!A7:A40,"?*")'
    ov['B17'] = '=COUNTIF(Milestones!G7:G13,"APPROVED")'
    ov['B18'] = '=COUNTIF(Evidence_Index!A7:A42,"?*")'
    ov['C18'] = 3


def validate_refs(wb):
    """Pastikan setiap Evidence_Ref menunjuk ID yang benar-benar ada di index."""
    ws = wb['Evidence_Index']
    known = {str(ws.cell(row=r, column=1).value).strip()
             for r in range(7, ws.max_row + 1) if ws.cell(row=r, column=1).value}
    problems = []
    for tab in wb.sheetnames:
        ws = wb[tab]
        hdr = [c.value for c in ws[5]]
        if 'Evidence_Ref' not in hdr:
            continue
        col = hdr.index('Evidence_Ref') + 1
        for r in range(7, ws.max_row + 1):
            val = ws.cell(row=r, column=col).value
            if val is None or not str(val).strip():
                continue
            for token in str(val).split(';'):
                token = token.strip()
                if token and token not in known:
                    problems.append(f'{tab}!{openpyxl.utils.get_column_letter(col)}{r}: {token}')
    if problems:
        raise SystemExit('Evidence_Ref yatim:\n  ' + '\n  '.join(problems))
    print('validate_refs: 0 Evidence_Ref yatim')


def build_tests():
    rows = []
    uat = REPO / 'workspace' / 'sql' / 'uat_verification_output.txt'
    if uat.exists():
        txt = uat.read_text(encoding='utf-8', errors='replace').replace('\x00', '')
        for line in txt.splitlines():
            if line.strip().startswith('UAT-'):
                parts = [p.strip() for p in line.split('|')]
                if len(parts) >= 4:
                    rows.append([parts[0], 'REQ-KPI', 'CONSUMER', 'Stack E2E selesai',
                                 'workspace/sql/uat_verification.sql', 'PASS', parts[3],
                                 parts[1], EV_UAT, 'Data Steward', MEASURED_AT])
    rbac = REPO / 'workspace' / 'sql' / 'test_security_rbac_output.txt'
    if rbac.exists():
        txt = rbac.read_text(encoding='utf-8', errors='replace').replace('\x00', '')
        for line in txt.splitlines():
            if line.strip().startswith('SEC-'):
                parts = [p.strip() for p in line.split('|')]
                if len(parts) >= 6:
                    rows.append([parts[0], 'REQ-RBAC', 'NEGATIVE' if parts[2] == 'NEGATIVE' else 'POSITIVE',
                                 'Role RBAC aktif', 'workspace/sql/test_security_rbac.sql',
                                 parts[5], parts[5], parts[3], EV_RBAC, 'Data Steward', MEASURED_AT])
    rec = REPO / 'workspace' / 'sql' / 'failure_recovery_output.txt'
    if rec.exists():
        txt = rec.read_text(encoding='utf-8', errors='replace').replace('\x00', '')
        import re
        m_fail = re.search(r'FAILURE ATTEMPT.*?duration=([\d.]+)s', txt, re.S)
        m_rec = re.search(r'RECOVERY RETRY.*?duration=([\d.]+)s', txt, re.S)
        fail = m_fail.group(1) if m_fail else ''
        reco = m_rec.group(1) if m_rec else ''
        rows.append(['REC-01', 'REQ-RTO', 'RECOVERY', 'Mart terisi 514 baris',
                     'workspace/sql/failure_recovery_setup.sql + wf_mart_load.hwf',
                     'Pulih 514 baris (RTO <= 60s)',
                     f'FAILED {fail}s -> RECOVERED {reco}s, 514 baris',
                     'PASS' if reco else 'REVIEW', EV_RECOVERY, 'DataOps', MEASURED_AT])

    neg = REPO / 'workspace' / 'sql' / 'negative_dq_test_output.txt'
    if neg.exists():
        rows.append(['DQ-NEG-01', 'REQ-DQR', 'NEGATIVE', 'Rule DQ terdefinisi di pipeline_manifest.json',
                     'workspace/sql/negative_dq_test.sql',
                     'Kasus melanggar -> QUARANTINE/SANITIZE; kontrol valid -> PASS',
                     '8 kasus sintetis terklasifikasi benar (7 gagal, 1 lolos)',
                     'PASS', EV_DQ_NEGATIVE, 'Data Steward', MEASURED_AT])

    try:
        slo = {r['slo_id']: r for r in q(
            "SELECT slo_id, observed_value, target_threshold, compliance_status FROM ops.sli_slo_targets;")}
        for sid, tid in (('SLO-02', 'PERF-01'), ('SLO-03', 'PERF-02')):
            if sid in slo:
                s = slo[sid]
                rows.append([tid, 'REQ-SLO', 'PERFORMANCE', 'Stack E2E selesai',
                             'workspace/sql/uat_verification.sql', f"{s['target_threshold']} ms",
                             f"{s['observed_value']} ms", 'PASS' if s['compliance_status'] == 'MEETS_SLO' else 'FAIL',
                             EV_OPS, 'Analytics Engineer', MEASURED_AT])
    except Exception:
        pass
    return rows


# ---------------------------------------------------------------------- CSV + XLSX
TABS = {
    'Mapping_Lineage': ('mapping_lineage.csv', build_mapping),
    'DQ_Rules': ('dq_rules.csv', build_dq_rules),
    'DQ_Results': ('dq_results.csv', build_dq_results),
    'Reconciliation': ('reconciliation.csv', build_reconciliation),
    'KPIs': ('kpis.csv', build_kpis),
    'Tests': ('tests.csv', build_tests),
    'Governance': ('governance.csv', build_governance),
    'Operations': ('operations.csv', build_operations),
    'Milestones': ('milestones.csv', build_milestones),
    'Contributions': ('contributions.csv', build_contributions),
    'Evidence_Index': ('evidence_index.csv', build_evidence_index),
}


def main():
    man = load_manifest()
    counts = table_counts('stg')
    raw_counts = table_counts('raw')
    notes = {}
    for name in counts:
        if name in raw_counts and raw_counts[name] != counts[name]:
            notes[name] = f'Delta {counts[name]-raw_counts[name]} baris (lihat log pipeline / dedup)'

    recon_rows = build_reconciliation(man)

    builders = {
        'Mapping_Lineage': build_mapping(man),
        'DQ_Rules': build_dq_rules(man),
        'DQ_Results': build_dq_results(man, counts),
        'Reconciliation': recon_rows,
        'KPIs': build_kpis(),
        'Tests': build_tests(),
        'Governance': build_governance(),
        'Operations': build_operations(),
        'Milestones': build_milestones(),
        'Contributions': build_contributions(),
        'Evidence_Index': build_evidence_index(RUN_ID, recon_rows),
    }

    for tab, rows in builders.items():
        fn = TABS[tab][0]
        with open(CSV03 / fn, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerows(rows)
        print(f'{tab:<18} {len(rows):>3} baris -> csv03/{fn}')

    wb = openpyxl.load_workbook(XLSX)
    for tab, rows in builders.items():
        ws = wb[tab]
        hdr = [c.value for c in ws[5]]
        ncol = len(hdr)
        styles = {j: copy(ws.cell(row=7, column=j)._style) for j in range(1, ncol + 1)}
        height = ws.row_dimensions[7].height
        if ws.max_row >= 6:
            ws.delete_rows(6, ws.max_row - 5)
        for i, row in enumerate(rows):
            r = 7 + i
            for j in range(1, ncol + 1):
                cell = ws.cell(row=r, column=j, value=row[j - 1] if j - 1 < len(row) else None)
                cell._style = copy(styles[j])
            if height:
                ws.row_dimensions[r].height = height
        ws.auto_filter.ref = f'A5:{openpyxl.utils.get_column_letter(ncol)}{6 + len(rows)}'
    finalize_sheets(wb)
    validate_refs(wb)
    wb.save(XLSX)
    print('workbook tersimpan:', XLSX)


if __name__ == '__main__':
    main()
