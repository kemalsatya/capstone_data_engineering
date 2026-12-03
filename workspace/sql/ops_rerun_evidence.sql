-- =============================================================================
-- ops_rerun_evidence.sql
-- Mencatat run E2E pasca penarikan adm1 beserta angka SLO terukur.
-- Dijalankan sekali setelah workflow E2E dan uji pemulihan selesai.
-- =============================================================================
INSERT INTO ops.etl_run_log (
  run_id, job_name, layer, run_mode, data_version,
  started_at, finished_at, duration_sec,
  rows_in, rows_out, rows_rejected, rows_warning,
  attempt_no, status, error_message, notes
) VALUES
  ('RUN-20261201-E2E-RERUN', 'wf_capstone_e2e_master.hwf', 'E2E', 'SNAPSHOT_COMPARE_IDEMPOTENT', 'v1.0-20261201',
   '2026-12-01 23:46:19+07', '2026-12-01 23:59:55+07', 816.09,
   1140953, 1140953, 0, 15626, 1, 'SUCCESS', NULL,
   'Verifikasi ulang pasca penarikan SRC-11 adm1; idempotensi 81 tabel, 0 baris berubah'),
  ('RUN-20261202000046-FAIL', 'wf_mart_load.hwf', 'MART', 'CONTROLLED_FAILURE_TEST', 'v1.0-20261201',
   '2026-12-02 00:00:46+07', '2026-12-02 00:00:58+07', 12.46,
   514, 0, 0, 0, 1, 'FAILED',
   'CONTROLLED_FAILURE_TEST: Simulated write fault during mart.fact_site_suitability load',
   'Uji kegagalan terkontrol: mart kosong saat gagal'),
  ('RUN-20261202000046-REC', 'wf_mart_load.hwf', 'MART', 'RECOVERY_RETRY', 'v1.0-20261201',
   '2026-12-02 00:00:58+07', '2026-12-02 00:01:10+07', 12.24,
   514, 514, 0, 0, 2, 'RECOVERED', NULL,
   'Pemulihan penuh 514 baris; RTO 12,24 detik')
ON CONFLICT (run_id) DO UPDATE SET
  status       = EXCLUDED.status,
  duration_sec = EXCLUDED.duration_sec,
  rows_out     = EXCLUDED.rows_out,
  notes        = EXCLUDED.notes;

UPDATE ops.sli_slo_targets SET observed_value = '816.09 (13m 36s)', compliance_status = 'MEETS_SLO' WHERE slo_id = 'SLO-01';
UPDATE ops.sli_slo_targets SET observed_value = '0.163',             compliance_status = 'MEETS_SLO' WHERE slo_id = 'SLO-02';
UPDATE ops.sli_slo_targets SET observed_value = '3.513',             compliance_status = 'MEETS_SLO' WHERE slo_id = 'SLO-03';
UPDATE ops.sli_slo_targets SET observed_value = '0 baris berubah (81 tabel)', compliance_status = 'MEETS_SLO' WHERE slo_id = 'SLO-04';
UPDATE ops.sli_slo_targets SET observed_value = '100% (514/514)',    compliance_status = 'MEETS_SLO' WHERE slo_id = 'SLO-05';
UPDATE ops.sli_slo_targets SET observed_value = '12.24',             compliance_status = 'MEETS_SLO' WHERE slo_id = 'SLO-06';

SELECT run_id, job_name, status, duration_sec FROM ops.etl_run_log ORDER BY started_at;
