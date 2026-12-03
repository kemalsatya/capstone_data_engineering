-- =============================================================================
-- failure_recovery_cleanup.sql
-- Melepas pemicu kegagalan terkontrol setelah uji pemulihan selesai.
-- =============================================================================
DROP TRIGGER IF EXISTS trg_controlled_failure ON mart.fact_site_suitability;
DROP FUNCTION IF EXISTS mart._controlled_failure();
SELECT 'trigger dilepas' AS status;
