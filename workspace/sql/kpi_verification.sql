-- =============================================================================
-- kpi_verification.sql  (A4)
-- Nilai observasi untuk 7 KPI yang dipakai di tab KPIs.
-- =============================================================================
SELECT
  (SELECT count(*) FROM mart.fact_site_suitability)                                   AS kpi_01_sites,
  (SELECT count(*) FROM mart.dim_provinsi)                                            AS kpi_01_provinces,
  (SELECT count(*) FROM mart.fact_site_suitability WHERE NOT is_knockout)             AS kpi_02_eligible,
  (SELECT count(*) FROM mart.fact_site_suitability WHERE is_knockout)                 AS kpi_03_knockout,
  (SELECT round(sum(param_value), 4) FROM mart.dim_parameter_scoring
     WHERE param_group = 'WEIGHT')                                                    AS kpi_04_weight_sum,
  (SELECT max(abs(f.composite_score - round(
        f.power_score       * (SELECT param_value FROM mart.dim_parameter_scoring WHERE param_key='weight_power')
      + f.safety_score      * (SELECT param_value FROM mart.dim_parameter_scoring WHERE param_key='weight_safety')
      + f.network_score     * (SELECT param_value FROM mart.dim_parameter_scoring WHERE param_key='weight_network')
      + f.environment_score * (SELECT param_value FROM mart.dim_parameter_scoring WHERE param_key='weight_environment'), 2)))
     FROM mart.fact_site_suitability f)                                               AS kpi_05_max_deviation,
  (SELECT coalesce(sum(quarantined_rows), 0) FROM semantic.v_dc_dq_governance)        AS kpi_06_quarantined,
  (SELECT coalesce(sum(warning_issues), 0)   FROM semantic.v_dc_dq_governance)        AS kpi_07_warnings,
  (SELECT max(composite_score) FROM mart.fact_site_suitability WHERE NOT is_knockout) AS max_score_eligible,
  (SELECT round(avg(composite_score), 2) FROM mart.fact_site_suitability WHERE NOT is_knockout) AS avg_score_eligible;
