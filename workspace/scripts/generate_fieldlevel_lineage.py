#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mapping lineage field-level: staging_column_map.csv -> CSV dengan kolom identik tab Mapping_Lineage."""
import collections
import csv
from pathlib import Path

WORKSPACE_DIR = Path(__file__).resolve().parents[1]
SRC = WORKSPACE_DIR / "python" / "profiling" / "profile_out" / "staging_column_map.csv"
OUT = WORKSPACE_DIR / "evidence" / "mapping_lineage_fieldlevel.csv"


def main() -> None:
    if not SRC.exists():
        raise FileNotFoundError(f"Berkas sumber tidak ditemukan: {SRC}")

    with SRC.open(encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))

    table_by_src: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for r in rows:
        if r["table"].strip():
            table_by_src[r["source_id"]][r["table"].strip()] += 1

    def table_for(r: dict) -> str:
        t = r["table"].strip()
        if t:
            return t
        c = table_by_src.get(r["source_id"])
        return c.most_common(1)[0][0] if c else ""

    out = []
    for i, r in enumerate(rows, 1):
        tbl = table_for(r)
        if not tbl:
            continue
        src_type = r["detected_type"].strip() or "text"
        tgt_type = r["pg_type_suggestion"].strip() or "text"
        transform = f"CAST {src_type} -> {tgt_type}"
        if r["warnings"].strip():
            transform += "; " + r["warnings"].strip()
        out.append([
            f"ML-{i:04d}",
            f"raw.{tbl}",
            r["source_column"],
            f"stg.{tbl}",
            r["db_column"],
            transform,
            "",
            "BUSINESS KEY" if r["candidate_key"].strip().upper() == "Y" else "",
            f"pl_stg_{tbl}.hpl",
            r["source_id"],
            "EV-11",
        ])

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "Mapping_ID", "Source_Asset", "Source_Field", "Target_Asset", "Target_Field",
            "Transform_Or_Join", "Source_Key", "Target_Key", "Hop_Job_File",
            "Upstream_Asset", "Evidence_Ref",
        ])
        w.writerows(out)

    print(f"{len(out)} baris -> {OUT}")
    print("per source:", dict(sorted(collections.Counter(o[9] for o in out).items())))
    print("tabel target:", sorted({o[3] for o in out}))


if __name__ == "__main__":
    main()