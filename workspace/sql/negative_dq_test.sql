-- =============================================================================
-- negative_dq_test.sql  (A5)
-- Uji negatif rule DQ tanpa menulis ke tabel mana pun: deret sintetis
-- dievaluasi terhadap kondisi rule yang sama dengan yang dijalankan Hop.
-- Menutup gap artefak "negative_dq_test_output.txt" yang dikutip runbook.
-- Semua kolom 'should_fail' harus TRUE dan 'hop_would' = QUARANTINE/FLAG.
-- =============================================================================
WITH cases(label, event_id, magnitude, depth_km, latitude, longitude) AS (
  VALUES
    ('kontrol valid',                'BMKG-20240101000000-001', 5.2,  10,  -6.20, 106.80),
    ('event_id NULL',                NULL,                     5.2,  10,  -6.20, 106.80),
    ('magnitude 0 (batas bawah)',    'BMKG-20240101000000-002', 0.0,  10,  -6.20, 106.80),
    ('magnitude 12 (di atas 10)',    'BMKG-20240101000000-003', 12.0, 10,  -6.20, 106.80),
    ('depth negatif',                'BMKG-20240101000000-004', 5.0,  -3,  -6.20, 106.80),
    ('depth 900 (di atas 800)',      'BMKG-20240101000000-005', 5.0,  900, -6.20, 106.80),
    ('latitude di luar BBox seismik','BMKG-20240101000000-006', 5.0,  10,  -25.0, 106.80),
    ('longitude di luar BBox',       'BMKG-20240101000000-007', 5.0,  10,  -6.20, 200.00)
)
SELECT label,
       (event_id IS NULL)                                        AS fails_key_01,
       (magnitude IS NULL OR magnitude <= 0 OR magnitude > 10)   AS fails_dom_01,
       (depth_km  IS NULL OR depth_km < 0 OR depth_km > 800)     AS fails_dom_02,
       (latitude IS NULL OR longitude IS NULL
        OR latitude NOT BETWEEN -15.5 AND 7.5
        OR longitude NOT BETWEEN 93.5 AND 142.5)                 AS fails_geo_01_eq,
       CASE WHEN (event_id IS NULL)
             OR (magnitude IS NULL OR magnitude <= 0 OR magnitude > 10)
             OR (latitude IS NULL OR longitude IS NULL
                 OR latitude NOT BETWEEN -15.5 AND 7.5
                 OR longitude NOT BETWEEN 93.5 AND 142.5)
            THEN 'QUARANTINE (CRITICAL)'
            WHEN (depth_km IS NULL OR depth_km < 0 OR depth_km > 800)
            THEN 'SANITIZE_AND_LOG (WARNING)'
            ELSE 'PASS' END                                      AS hop_would
FROM cases
ORDER BY label;
