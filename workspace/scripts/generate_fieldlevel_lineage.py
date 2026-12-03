#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mapping lineage field-level: staging_column_map.csv -> CSV dengan kolom identik tab Mapping_Lineage."""
import csv
import collections
import os

BASE = r'k:\zother\Code\FROM GITHUB\data-engineering\capstone_data_engineering\workspace'
SRC = os.path.join(BASE, 'python', 'profiling', 'profile_out', 'staging_column_map.csv')
OUT = os.path.join(BASE, 'evidence', 'mapping_lineage_fieldlevel.csv')

rows = list(csv.DictReader(open(SRC, encoding='utf-8-sig')))
table_by_src = collections.defaultdict(collections.Counter)
for r in rows:
    if r['table'].strip():
        table_by_src[r['source_id']][r['table'].strip()] += 1

def table_for(r):
    t = r['table'].strip()
    if t:
        return t
    c = table_by_src.get(r['source_id'])
    return c.most_common(1)[0][0] if c else ''

out = []
for i, r in enumerate(rows, 1):
    tbl = table_for(r)
    if not tbl:
        continue
    src_type = r['detected_type'].strip() or 'text'
    tgt_type = r['pg_type_suggestion'].strip() or 'text'
    transform = f"CAST {src_type} -> {tgt_type}"
    if r['warnings'].strip():
        transform += '; ' + r['warnings'].strip()
    out.append([
        f'ML-{i:04d}',
        f'raw.{tbl}',
        r['source_column'],
        f'stg.{tbl}',
        r['db_column'],
        transform,
        '',
        'BUSINESS KEY' if r['candidate_key'].strip().upper() == 'Y' else '',
        f'pl_stg_{tbl}.hpl',
        r['source_id'],
        f'EV-ML-{i:04d}',
    ])

with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Mapping_ID', 'Source_Asset', 'Source_Field', 'Target_Asset', 'Target_Field',
                'Transform_Or_Join', 'Source_Key', 'Target_Key', 'Hop_Job_File',
                'Upstream_Asset', 'Evidence_Ref'])
    w.writerows(out)

print(f'{len(out)} baris -> {OUT}')
print('per source:', dict(sorted(collections.Counter(o[9] for o in out).items())))
print('tabel target:', sorted({o[3] for o in out}))
