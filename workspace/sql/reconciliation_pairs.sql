-- =============================================================================
-- reconciliation_pairs.sql  (A3)
-- Pasangan raw.X -> stg.X dengan delta baris dan rasio kecocokan.
-- =============================================================================
WITH raw_c AS (
  SELECT table_name,
         (xpath('/row/c/text()', query_to_xml(
            format('select count(*) as c from raw.%I', table_name), false, true, '')))[1]::text::bigint AS n
  FROM information_schema.tables
  WHERE table_schema = 'raw' AND table_type = 'BASE TABLE' AND table_name <> 'sales_orders'
),
stg_c AS (
  SELECT table_name,
         (xpath('/row/c/text()', query_to_xml(
            format('select count(*) as c from stg.%I', table_name), false, true, '')))[1]::text::bigint AS n
  FROM information_schema.tables
  WHERE table_schema = 'stg' AND table_type = 'BASE TABLE' AND table_name <> 'sales_orders'
)
SELECT coalesce(r.table_name, s.table_name) AS dataset,
       r.n                                   AS source_rows,
       s.n                                   AS target_rows,
       coalesce(s.n, 0) - coalesce(r.n, 0)   AS delta_rows,
       CASE WHEN r.n IS NULL OR s.n IS NULL THEN NULL
            ELSE round(least(r.n, s.n)::numeric / nullif(greatest(r.n, s.n), 0), 6)
       END                                   AS count_match_rate,
       CASE WHEN coalesce(s.n,0) = coalesce(r.n,0) THEN 'MATCH' ELSE 'REVIEW' END AS check_status
FROM raw_c r
FULL JOIN stg_c s USING (table_name)
ORDER BY dataset;
