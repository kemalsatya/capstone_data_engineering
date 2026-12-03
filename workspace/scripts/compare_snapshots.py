import os
import sys

BASE = r'k:\zother\Code\FROM GITHUB\data-engineering\capstone_data_engineering\workspace\sql'
before = {}
after = {}
for name, target in (('snapshot_before_new.txt', before), ('snapshot_after_new.txt', after)):
    p = os.path.join(BASE, name)
    for line in open(p, encoding='utf-8', errors='replace'):
        line = line.strip().replace('\x00', '')
        if not line or line.count('|') != 2:
            continue
        s, t, n = line.split('|')
        target[f'{s}|{t}'] = int(n)

keys = sorted(set(before) | set(after))
diff = [(k, before.get(k), after.get(k)) for k in keys if before.get(k) != after.get(k)]
print(f'tabel dibandingkan : {len(keys)}')
print(f'tabel berubah      : {len(diff)}')
for k, b, a in diff[:20]:
    print(f'   {k}: {b} -> {a}')
print(f'\nIDEMPOTENT: {"YES" if not diff else "NO"}')
total_before = sum(before.values())
total_after = sum(after.values())
print(f'total baris before={total_before} after={total_after} delta={total_after-total_before}')
