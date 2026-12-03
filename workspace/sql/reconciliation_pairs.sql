-- =============================================================================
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

  SELECT 'src_02_bnpb_bencana' AS table_name, 'flooded_house' AS metric_column, 'total_rumah_terendam' AS metric_key, 'rumah' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(flooded_house) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(flooded_house)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_02_bnpb_bencana
  UNION ALL
  SELECT 'src_03_iklim_harian' AS table_name, 'rr' AS metric_column, 'total_curah_hujan' AS metric_key, 'mm' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(rr) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(rr)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_03_iklim_harian
  UNION ALL
  SELECT 'src_04_fitur_kabkota' AS table_name, 'population_2024' AS metric_column, 'total_penduduk' AS metric_key, 'jiwa' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(population_2024) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(population_2024)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_04_fitur_kabkota
  UNION ALL
  SELECT 'src_05_opencellid' AS table_name, 'samples' AS metric_column, 'total_sampel' AS metric_key, 'sampel' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(samples) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(samples)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_05_opencellid
  UNION ALL
  SELECT 'src_06_ookla_tiles' AS table_name, 'tests' AS metric_column, 'total_tes' AS metric_key, 'tes' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(tests) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(tests)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_06_ookla_tiles
  UNION ALL
  SELECT 'src_07_gppd' AS table_name, 'capacity_mw' AS metric_column, 'total_kapasitas' AS metric_key, 'MW' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(capacity_mw) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(capacity_mw)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_07_gppd
  UNION ALL
  SELECT 'src_09_pop_isp' AS table_name, 'sebaran_pop_isp' AS metric_column, 'total_pop_isp' AS metric_key, 'PoP' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(sebaran_pop_isp) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(sebaran_pop_isp)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_09_pop_isp
  UNION ALL
  SELECT 'src_11_adm2' AS table_name, 'area_sqkm' AS metric_column, 'total_luas' AS metric_key, 'km2' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(area_sqkm) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(area_sqkm)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_11_adm2
  UNION ALL
  SELECT 'src_12_penduduk_provinsi' AS table_name, 'jumlah_penduduk_ribu' AS metric_column, 'total_penduduk' AS metric_key, 'ribu jiwa' AS metric_unit,
         round(coalesce(sum(CASE WHEN btrim(jumlah_penduduk_ribu) ~ '^-?[0-9]+(\.[0-9]+)?$' THEN btrim(jumlah_penduduk_ribu)::numeric END), 0), 2) AS metric_sum
  FROM raw.src_12_penduduk_provinsi
),
stg_m AS (

  SELECT 'src_02_bnpb_bencana' AS table_name, 'flooded_house' AS metric_column, 'total_rumah_terendam' AS metric_key, 'rumah' AS metric_unit,
         round(coalesce(sum(flooded_house)::numeric, 0), 2) AS metric_sum
  FROM stg.src_02_bnpb_bencana
  UNION ALL
  SELECT 'src_03_iklim_harian' AS table_name, 'rr' AS metric_column, 'total_curah_hujan' AS metric_key, 'mm' AS metric_unit,
         round(coalesce(sum(rr)::numeric, 0), 2) AS metric_sum
  FROM stg.src_03_iklim_harian
  UNION ALL
  SELECT 'src_04_fitur_kabkota' AS table_name, 'population_2024' AS metric_column, 'total_penduduk' AS metric_key, 'jiwa' AS metric_unit,
         round(coalesce(sum(population_2024)::numeric, 0), 2) AS metric_sum
  FROM stg.src_04_fitur_kabkota
  UNION ALL
  SELECT 'src_05_opencellid' AS table_name, 'samples' AS metric_column, 'total_sampel' AS metric_key, 'sampel' AS metric_unit,
         round(coalesce(sum(samples)::numeric, 0), 2) AS metric_sum
  FROM stg.src_05_opencellid
  UNION ALL
  SELECT 'src_06_ookla_tiles' AS table_name, 'tests' AS metric_column, 'total_tes' AS metric_key, 'tes' AS metric_unit,
         round(coalesce(sum(tests)::numeric, 0), 2) AS metric_sum
  FROM stg.src_06_ookla_tiles
  UNION ALL
  SELECT 'src_07_gppd' AS table_name, 'capacity_mw' AS metric_column, 'total_kapasitas' AS metric_key, 'MW' AS metric_unit,
         round(coalesce(sum(capacity_mw)::numeric, 0), 2) AS metric_sum
  FROM stg.src_07_gppd
  UNION ALL
  SELECT 'src_09_pop_isp' AS table_name, 'sebaran_pop_isp' AS metric_column, 'total_pop_isp' AS metric_key, 'PoP' AS metric_unit,
         round(coalesce(sum(sebaran_pop_isp)::numeric, 0), 2) AS metric_sum
  FROM stg.src_09_pop_isp
  UNION ALL
  SELECT 'src_11_adm2' AS table_name, 'area_sqkm' AS metric_column, 'total_luas' AS metric_key, 'km2' AS metric_unit,
         round(coalesce(sum(area_sqkm)::numeric, 0), 2) AS metric_sum
  FROM stg.src_11_adm2
  UNION ALL
  SELECT 'src_12_penduduk_provinsi' AS table_name, 'jumlah_penduduk_ribu' AS metric_column, 'total_penduduk' AS metric_key, 'ribu jiwa' AS metric_unit,
         round(coalesce(sum(jumlah_penduduk_ribu)::numeric, 0), 2) AS metric_sum
  FROM stg.src_12_penduduk_provinsi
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
