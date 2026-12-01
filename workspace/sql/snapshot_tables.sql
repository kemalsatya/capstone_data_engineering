-- =============================================================================
-- snapshot_tables.sql
-- Sidik jari jumlah baris seluruh tabel pada 7 skema, format: schema|table|rows
-- Dipakai untuk uji idempotensi (snapshot_before vs snapshot_after).
-- Jalankan dengan: psql -At -f snapshot_tables.sql
-- =============================================================================
SELECT table_schema || '|' || table_name || '|' ||
       (xpath('/row/c/text()', query_to_xml(
          format('select count(*) as c from %I.%I', table_schema, table_name),
          false, true, '')))[1]::text
FROM information_schema.tables
WHERE table_schema IN ('raw', 'stg', 'dq', 'mdm', 'vault', 'bv', 'mart')
  AND table_type = 'BASE TABLE'
ORDER BY 1;
