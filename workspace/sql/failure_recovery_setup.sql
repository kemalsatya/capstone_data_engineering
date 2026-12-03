-- =============================================================================
-- failure_recovery_setup.sql
-- Memasang pemicu yang sengaja menggagalkan penulisan ke mart.fact_site_suitability
-- untuk menguji jalur kegagalan terkontrol (dipakai bersama wf_mart_load.hwf).
-- Bersihkan dengan failure_recovery_cleanup.sql setelah uji.
-- =============================================================================
CREATE OR REPLACE FUNCTION mart._controlled_failure()
RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'CONTROLLED_FAILURE_TEST: Simulated write fault during mart.fact_site_suitability load';
END;
$$;

DROP TRIGGER IF EXISTS trg_controlled_failure ON mart.fact_site_suitability;
CREATE TRIGGER trg_controlled_failure
  BEFORE INSERT ON mart.fact_site_suitability
  FOR EACH ROW EXECUTE FUNCTION mart._controlled_failure();

SELECT 'trigger terpasang' AS status;
