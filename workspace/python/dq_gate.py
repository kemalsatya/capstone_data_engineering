#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dq_gate.py - Gerbang kualitas data antara Staging dan Raw Vault.

Pipeline pl_stg_* memisahkan baris CRITICAL ke dq.quarantine_records lalu tetap berstatus
sukses, sehingga run yang datanya rusak pun bisa lanjut sampai mart. Skrip ini membaca hasil
staging dan menggagalkan rantai (exit 1) bila batch terakhir tiap sumber tidak layak.

Cakupan: untuk setiap tabel raw.src_*, batch terbaru per _src_file (aturan yang sama dengan
wf_stg_master: MAX(_batch_id)). run_id di dq.* sama dengan _batch_id raw tersebut.

Pemeriksaan per sumber:
  1. Ada batch raw                                  (jika tidak: GAGAL)
  2. Tabel stg.<nama sama> ada
  3. Baris terkarantina / baris raw        <= --max-quarantine-pct (default 0 = tidak boleh ada)
  4. Isu CRITICAL harus punya karantina    (CRITICAL > 0 tapi karantina 0 = baris CRITICAL lolos ke stg)
  5. (Baris stg + karantina) / baris raw   >= --min-stg-pct        (default 90; selisihnya = baris
     yang hilang tanpa penjelasan. Baseline: SRC-02 98,9% karena deduplikasi, sumber lain 100%)
HIGH dan WARNING hanya dilaporkan (WARNING normal: mis. nilai pecahan SRC-02).

Pemakaian:
  python3 dq_gate.py                         # semua sumber, mode enforce
  python3 dq_gate.py --only SRC-02,SRC-12
  python3 dq_gate.py --mode warn             # laporkan saja, exit 0
  python3 dq_gate.py --max-quarantine-pct 1  # toleransi 1% karantina

Koneksi: LAB_DB_HOST/PORT/NAME/USER/PASSWORD (sama dengan loaders.py).
Exit code: 0 = lulus (atau mode warn), 1 = gagal gerbang, 2 = error teknis.
"""
import argparse
import os
import re
import sys

import psycopg2
from psycopg2 import sql

TABLE_RE = re.compile(r"^src_(\d{2})_[a-z0-9_]+$")


def get_db_conn():
    return psycopg2.connect(
        host=os.environ.get("LAB_DB_HOST", "postgres"),
        port=int(os.environ.get("LAB_DB_PORT", "5432")),
        dbname=os.environ.get("LAB_DB_NAME", "labdata"),
        user=os.environ.get("LAB_DB_USER", "labuser"),
        password=os.environ.get("LAB_DB_PASSWORD", ""),
    )


def list_tables(cur, schema):
    cur.execute(
        "SELECT table_name FROM information_schema.tables "
        "WHERE table_schema = %s AND table_name ~ '^src_[0-9]{2}_' ORDER BY 1",
        (schema,),
    )
    return {r[0] for r in cur.fetchall() if TABLE_RE.match(r[0])}


def evaluate(cur, table, stg_tables, args):
    """Hitung metrik satu sumber dan kembalikan dict hasil + daftar kegagalan."""
    res = {"table": table, "src": f"SRC-{TABLE_RE.match(table).group(1)}",
           "raw_rows": 0, "stg_rows": None, "quarantined": 0,
           "critical": 0, "high": 0, "warning": 0, "fails": [], "top_rules": []}

    cur.execute(sql.SQL("SELECT MAX(_batch_id) FROM raw.{} GROUP BY _src_file").format(sql.Identifier(table)))
    batches = [r[0] for r in cur.fetchall()]
    if not batches:
        res["fails"].append("tidak ada batch raw (ingestion belum jalan?)")
        return res

    cur.execute(sql.SQL("SELECT count(*) FROM raw.{} WHERE _batch_id = ANY(%s)").format(sql.Identifier(table)), (batches,))
    res["raw_rows"] = cur.fetchone()[0]

    if table in stg_tables:
        cur.execute(sql.SQL("SELECT count(*) FROM stg.{} WHERE _batch_id = ANY(%s)").format(sql.Identifier(table)), (batches,))
        res["stg_rows"] = cur.fetchone()[0]
    else:
        res["fails"].append(f"tabel stg.{table} tidak ada")

    names = [f"raw.{table}", f"stg.{table}"]
    cur.execute(
        "SELECT count(*) FROM dq.quarantine_records WHERE source_table = ANY(%s) AND run_id = ANY(%s)",
        (names, batches),
    )
    res["quarantined"] = cur.fetchone()[0]

    cur.execute(
        "SELECT severity, count(*) FROM dq.capstone_quality_issues "
        "WHERE source_table = ANY(%s) AND run_id = ANY(%s) GROUP BY severity",
        (names, batches),
    )
    for sev, n in cur.fetchall():
        key = sev.lower()
        if key in res:
            res[key] = n

    raw = res["raw_rows"]
    q_pct = 100.0 * res["quarantined"] / raw if raw else 0.0
    if q_pct > args.max_quarantine_pct:
        res["fails"].append(f"karantina {res['quarantined']:,} baris ({q_pct:.2f}%) > {args.max_quarantine_pct}%")
    if res["critical"] > 0 and res["quarantined"] == 0:
        res["fails"].append(f"{res['critical']:,} isu CRITICAL tanpa karantina (baris CRITICAL mungkin lolos ke staging)")
    if res["stg_rows"] is not None and raw:
        cover = 100.0 * (res["stg_rows"] + res["quarantined"]) / raw
        if cover < args.min_stg_pct:
            res["fails"].append(
                f"stg + karantina hanya {cover:.1f}% dari raw "
                f"({res['stg_rows'] + res['quarantined']:,}/{raw:,}) < {args.min_stg_pct}%"
            )
    if raw == 0:
        res["fails"].append("batch raw terakhir kosong")

    if res["quarantined"]:
        cur.execute(
            "SELECT rule_id, count(*) FROM dq.quarantine_records "
            "WHERE source_table = ANY(%s) AND run_id = ANY(%s) "
            "GROUP BY rule_id ORDER BY 2 DESC, 1 LIMIT 5",
            (names, batches),
        )
        res["top_rules"] = cur.fetchall()
    return res


def main():
    ap = argparse.ArgumentParser(description="Gerbang DQ antara Staging dan Raw Vault.")
    ap.add_argument("--only", default="", help="Filter sumber, mis. SRC-02,SRC-12. Kosong = semua")
    ap.add_argument("--mode", choices=["enforce", "warn"], default="enforce",
                    help="enforce = exit 1 bila gagal; warn = laporkan saja (exit 0)")
    ap.add_argument("--max-quarantine-pct", type=float, default=0.0,
                    help="Batas %% baris raw yang boleh terkarantina (default 0)")
    ap.add_argument("--min-stg-pct", type=float, default=90.0,
                    help="Minimum %% (baris stg + karantina) terhadap raw (default 90)")
    args = ap.parse_args()

    only = {s.strip().upper() for s in args.only.split(",") if s.strip()}

    try:
        conn = get_db_conn()
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: tidak bisa terhubung ke database: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2

    try:
        with conn, conn.cursor() as cur:
            raw_tables = sorted(list_tables(cur, "raw"))
            stg_tables = list_tables(cur, "stg")
            if only:
                raw_tables = [t for t in raw_tables if f"SRC-{TABLE_RE.match(t).group(1)}" in only]
            if not raw_tables:
                print("ERROR: tidak ada tabel raw.src_* yang cocok", file=sys.stderr)
                return 2
            results = [evaluate(cur, t, stg_tables, args) for t in raw_tables]
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: pemeriksaan DQ gagal: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    finally:
        conn.close()

    print(f"{'tabel':32} {'raw':>10} {'stg':>10} {'karantina':>10} {'CRIT':>6} {'HIGH':>6} {'WARN':>6}  status")
    print("-" * 100)
    for r in results:
        stg = "-" if r["stg_rows"] is None else f"{r['stg_rows']:,}"
        status = "GAGAL" if r["fails"] else "ok"
        print(f"{r['table']:32} {r['raw_rows']:>10,} {stg:>10} {r['quarantined']:>10,} "
              f"{r['critical']:>6,} {r['high']:>6,} {r['warning']:>6,}  {status}")

    failed = [r for r in results if r["fails"]]
    for r in failed:
        print(f"\n[{r['src']}] {r['table']}")
        for msg in r["fails"]:
            print(f"  - {msg}")
        for rule_id, n in r["top_rules"]:
            print(f"    aturan {rule_id}: {n:,} baris (detail: dq.quarantine_records)")

    if failed:
        names = ", ".join(sorted({r["src"] for r in failed}))
        if args.mode == "warn":
            print(f"\nGATE DQ: PERINGATAN ({len(failed)} sumber bermasalah: {names}); mode warn, rantai dilanjutkan.")
            return 0
        print(f"\nGATE DQ: GAGAL ({len(failed)} sumber bermasalah: {names}). "
              "Audit dq.quarantine_records, perbaiki sumber, muat ulang raw, lalu jalankan ulang.")
        return 1

    print(f"\nGATE DQ: LULUS ({len(results)} sumber diperiksa).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
