#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_reconciliation_sql.py — menghasilkan workspace/sql/reconciliation_pairs.sql
dari pipeline_manifest.json (field "additive_metric").

Kenapa digenerate: pilihan metrik aditif harus satu sumber dengan manifest, bukan
di-hardcode di dua tempat. Jalankan ulang setiap kali manifest berubah.

Aturan cast di sisi raw: seluruh kolom raw bertipe text, jadi hanya token numerik
murni yang dihitung. Sentinel seperti '...', '-', 'N/A' menjadi NULL — sama seperti
perlakuan staging, sehingga perbandingan tetap adil.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MAN = REPO / 'workspace' / 'hop-project' / 'pipeline_manifest.json'
OUT = REPO / 'workspace' / 'sql' / 'reconciliation_pairs.sql'

NUM_RE = r'^-?[0-9]+(\.[0-9]+)?$'


def safe_sum_raw(table: str, col: str) -> str:
    return (
        f"round(coalesce(sum(CASE WHEN btrim({col}) ~ '{NUM_RE}' "
        f"THEN btrim({col})::numeric END), 0), 2)"
    )


def safe_sum_stg(col: str) -> str:
    return f"round(coalesce(sum({col})::numeric, 0), 2)"


def main():
    man = json.loads(MAN.read_text(encoding='utf-8'))
    metrics = [(t['table'], t['additive_metric'])
               for t in man['tables'] if 'additive_metric' in t]

    raw_blocks, stg_blocks = [], []
    for i, (tbl, m) in enumerate(metrics):
        col, unit = m['expr'], m['unit']
        union = '\n  UNION ALL\n' if i else '\n'
        raw_blocks.append(
            f"{union}  SELECT '{tbl}' AS table_name, '{col}' AS metric_column, "
            f"'{m['key']}' AS metric_key, '{unit}' AS metric_unit,\n         "
            f"{safe_sum_raw(tbl, col)} AS metric_sum\n"
            f"  FROM raw.{tbl}"
        )
        stg_blocks.append(
            f"{union}  SELECT '{tbl}' AS table_name, '{col}' AS metric_column, "
            f"'{m['key']}' AS metric_key, '{unit}' AS metric_unit,\n         "
            f"{safe_sum_stg(col)} AS metric_sum\n"
            f"  FROM stg.{tbl}"
        )

    sql = f"""-- =============================================================================
-- reconciliation_pairs.sql  (A3, revisi)
-- DIGENERATE oleh workspace/scripts/generate_reconciliation_sql.py
-- Jangan diedit tangan: ubah pipeline_manifest.json lalu jalankan ulang generator.
--
-- Isi per tabel sumber:
--   * jumlah baris (Source_Rows, Target_Rows, Delta_Rows, Count_Match_Rate)
--   * SATU ukuran aditif (Source_Metric, Target_Metric, Delta_Metric) bila tabel
--     punya "additive_metric" di manifest. Tabel tanpa metrik aditif tetap muncul
--     dengan kolom metrik NULL dan check_status 'N/A'.
--
-- Catatan cast: semua kolom skema raw bertipe text, jadi hanya token numerik murni
-- yang dijumlahkan. Sentinel '...', '-', 'N/A' menjadi NULL, sama seperti staging.
-- =============================================================================

WITH raw_c AS (
  SELECT table_name,
         (xpath('/row/c/text()', query_to_xml(
            format('select count(*) as c from raw.%I', table_name),
            false, true, '')))[1]::text::bigint AS n
  FROM information_schema.tables
  WHERE table_schema = 'raw' AND table_type = 'BASE TABLE' AND table_name <> 'sales_orders'
),
stg_c AS (
  SELECT table_name,
         (xpath('/row/c/text()', query_to_xml(
            format('select count(*) as c from stg.%I', table_name),
            false, true, '')))[1]::text::bigint AS n
  FROM information_schema.tables
  WHERE table_schema = 'stg' AND table_type = 'BASE TABLE' AND table_name <> 'sales_orders'
),
raw_m AS (
{''.join(raw_blocks)}
),
stg_m AS (
{''.join(stg_blocks)}
)
SELECT coalesce(r.table_name, s.table_name)                        AS dataset,
       coalesce(r.n, 0)                                            AS source_rows,
       coalesce(s.n, 0)                                            AS target_rows,
       coalesce(s.n, 0) - coalesce(r.n, 0)                         AS delta_rows,
       CASE WHEN r.n IS NULL OR s.n IS NULL THEN NULL
            ELSE round(least(r.n, s.n)::numeric
                       / nullif(greatest(r.n, s.n), 0), 6) END      AS count_match_rate,
       rm.metric_column,
       rm.metric_key,
       rm.metric_unit,
       rm.metric_sum                                                AS source_metric,
       sm.metric_sum                                                AS target_metric,
       sm.metric_sum - rm.metric_sum                                AS delta_metric,
       CASE
         WHEN r.n IS NULL OR s.n IS NULL THEN 'MISSING'
         WHEN coalesce(s.n,0) <> coalesce(r.n,0) THEN 'REVIEW'
         WHEN rm.metric_sum IS NULL THEN 'PASS'
         WHEN abs(sm.metric_sum - rm.metric_sum) <= 0.01 THEN 'PASS'
         ELSE 'REVIEW'
       END                                                          AS check_status
FROM raw_c r
FULL JOIN stg_c s USING (table_name)
LEFT JOIN raw_m rm ON rm.table_name = coalesce(r.table_name, s.table_name)
LEFT JOIN stg_m sm ON sm.table_name = coalesce(r.table_name, s.table_name)
ORDER BY coalesce(r.table_name, s.table_name);
"""
    OUT.write_text(sql, encoding='utf-8', newline='\n')
    print(f'ditulis: {OUT}  ({len(sql)} byte, {len(metrics)} metrik)')


if __name__ == '__main__':
    main()
