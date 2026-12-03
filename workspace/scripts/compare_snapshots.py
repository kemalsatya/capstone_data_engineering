#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
compare_snapshots.py — Membandingkan snapshot jumlah baris lintas skema/tabel
sebelum dan sesudah eksekusi ulang workflow E2E (uji idempotensi).

Penggunaan:
  python workspace/scripts/compare_snapshots.py
  python workspace/scripts/compare_snapshots.py --before workspace/sql/snapshot_before.txt --after workspace/sql/snapshot_after.txt
"""
import argparse
import sys
from pathlib import Path

SQL_DIR = Path(__file__).resolve().parents[1] / "sql"


def load_snapshot(path: Path) -> dict[str, int]:
    data: dict[str, int] = {}
    if not path.exists():
        raise FileNotFoundError(f"Berkas snapshot tidak ditemukan: {path}")
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip().replace("\x00", "")
        if not line or line.count("|") != 2:
            continue
        schema, table, count_str = [p.strip() for p in line.split("|")]
        if count_str.isdigit():
            data[f"{schema}|{table}"] = int(count_str)
    return data


def main() -> int:
    ap = argparse.ArgumentParser(description="Bandingkan snapshot before vs after idempotensi.")
    ap.add_argument("--before", type=Path, default=SQL_DIR / "snapshot_before.txt")
    ap.add_argument("--after", type=Path, default=SQL_DIR / "snapshot_after.txt")
    args = ap.parse_args()

    before = load_snapshot(args.before)
    after = load_snapshot(args.after)

    keys = sorted(set(before) | set(after))
    diff = [(k, before.get(k), after.get(k)) for k in keys if before.get(k) != after.get(k)]

    print(f"tabel dibandingkan : {len(keys)}")
    print(f"tabel berubah      : {len(diff)}")
    for k, b, a in diff[:20]:
        print(f"   {k}: {b} -> {a}")
    print(f'\nIDEMPOTENT: {"YES" if not diff else "NO"}')
    total_before = sum(before.values())
    total_after = sum(after.values())
    print(f"total baris before={total_before} after={total_after} delta={total_after - total_before}")
    return 0 if not diff else 1


if __name__ == "__main__":
    sys.exit(main())