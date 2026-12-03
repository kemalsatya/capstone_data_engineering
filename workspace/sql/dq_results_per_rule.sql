-- =============================================================================
-- dq_results_per_rule.sql  (A2)
-- Sumber baris tab DQ_Results: jumlah baris gagal per rule_id per tabel.
-- rule_id yang tidak muncul di sini berarti 0 temuan pada run terakhir.
-- =============================================================================
WITH issues AS (
  SELECT rule_id,
         regexp_replace(source_table, '^raw\.', '') AS tbl,
         count(*) AS n
  FROM dq.capstone_quality_issues
  GROUP BY 1, 2
),
quarantine AS (
  SELECT rule_id,
         regexp_replace(source_table, '^raw\.', '') AS tbl,
         count(*) AS n
  FROM dq.quarantine_records
  GROUP BY 1, 2
)
SELECT i.rule_id,
       i.tbl                     AS dataset,
       i.n                       AS warning_rows,
       coalesce(q.n, 0)          AS quarantined_rows,
       i.n + coalesce(q.n, 0)    AS total_failed
FROM issues i
LEFT JOIN quarantine q USING (rule_id, tbl)
ORDER BY i.rule_id, dataset;
