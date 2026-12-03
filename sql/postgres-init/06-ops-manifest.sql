-- Bukti file sumber -> ops.source_file_manifest. Lengkapi file_url bila kosong dan downloaded_by sebelum dijalankan.

INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-01', 'BMKG_Earthquake_Catalog.csv', 'https://data.mendeley.com/datasets/zmzywny59b/1', '113afb060675f8d90e9ec3f4bcc8490a25aead2135a7a3636423a80143cf18c8', 18974206, 217807, 'CC BY 4.0 (atribusi BMKG)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-02', 'data_bencana.xlsx', 'https://www.kaggle.com/datasets/maudiana/indonesia-natural-disaster-dataset-bnpb-records', '6d0519e077f1a23c0b0e760ea81264f23272bb212f9ec34844598be825f2e225', 2011818, 28773, 'lihat panel License di halaman Kaggle (data asal BNPB)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-03', 'climate_data.csv', 'https://www.kaggle.com/datasets/greegtitan/indonesia-climate', '27d07d8b92824d4619bbb835d4f5464e4d57971735d2df1890ab6e3ffa7f5f9b', 35844405, 589265, 'lihat panel License di halaman Kaggle (atribusi BMKG)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-03', 'province_detail.csv', 'https://www.kaggle.com/datasets/greegtitan/indonesia-climate', '54b4f3b291ba1809a50c2f6b6d05d70e70fc5bc1803c292a76d8f12541b1f8b8', 614, 34, 'lihat panel License di halaman Kaggle (atribusi BMKG)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-03', 'station_detail.csv', 'https://www.kaggle.com/datasets/greegtitan/indonesia-climate', '63e96ad743ebad6328628de0d4ff289678a78fdb3d88c6067fe5345dcb6d6d6c', 14985, 192, 'lihat panel License di halaman Kaggle (atribusi BMKG)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-04', 'data_dictionary.csv', 'https://data.mendeley.com/datasets/xxx26vkpsb/1', '39c8a1b4b1d981ad4802c24699365d88366dd2ff0cb7ac4369017d6b42e49bbc', 6442, 45, 'CC BY 4.0', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-04', 'master_features_v4.csv', 'https://data.mendeley.com/datasets/xxx26vkpsb/1', '320d1eb62f0e828b03b1ed694943d1d534b36807edc538a566384e4eb201970f', 222578, 514, 'CC BY 4.0', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-05', 'Cell Towers in Indonesia 510.csv', 'https://opencellid.org', 'cbbede29a721eb4cbccc3f4792b8a6492d062d4ee16cad0e1127cf530fed1fe8', 5071041, 64534, 'CC BY-SA 4.0 (atribusi OpenCelliD)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-06', 'ookla_fixed_2024q4_indonesia.csv', 'https://ookla-open-data.s3.amazonaws.com/parquet/performance/type=fixed/year=2024/quarter=4/', '98fe8473199de1425e8f4e409097a82ed6e3bff09217ef06e702cf3a059673b0', 72131391, 236268, 'CC BY-NC-SA 4.0 (non-komersial, atribusi Ookla)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-07', 'global_power_plant_database.csv', 'https://datasets.wri.org/dataset/globalpowerplantdatabase', '4b1f93e0fd93664f18684d9b05d0a52ed9658c6a8cf0d21ff2520791379ba7fc', 11973385, 178, 'CC BY 4.0', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-08', 'Gardu Induk dan Elektrik.csv', 'https://overpass-turbo.eu', 'a8f597d8fc53d08f5bc57a56964fac25ffe4576fb5696c49c72d4d69f8156eaa', 720104, 2823, 'ODbL (atribusi (c) OpenStreetMap contributors)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-09', 'sebaran-point-of-presence-pop-layanan-jasa-internet-service-provider-isp_2026-12-01.csv', 'https://datahub.komdigi.go.id/public/detail-data/173', 'dc50bd60bee47916822c5c8312e81ebe0eb97b293bd0a312595a4e5ab9985383', 1842, 34, 'Data publik (atribusi Komdigi)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-10', 'Komponen Penyusun Indeks Kualitas Lingkungan Hidup Menurut Provinsi, 2021.csv', 'https://www.bps.go.id', '5852fc451eb750b86c48ec6365d5584766d8f3d7719192747bfdeab4069fcaba', 2038, 38, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-10', 'Komponen Penyusun Indeks Kualitas Lingkungan Hidup Menurut Provinsi, 2022.csv', 'https://www.bps.go.id', 'bc105c9ddf344f82b6c7cbf7e4ed24c1d2a576fb22848f4522ed22a1c0d3b780', 2031, 38, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-10', 'Komponen Penyusun Indeks Kualitas Lingkungan Hidup Menurut Provinsi, 2023.csv', 'https://www.bps.go.id', '06ca43745149cedea0ade1f5e2b2f2605ba07cc2433960436d26229bec73f47d', 2120, 38, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-10', 'Komponen Penyusun Indeks Kualitas Lingkungan Hidup Menurut Provinsi, 2024.csv', 'https://www.bps.go.id', '820554f61013936b432f91caebed34b9ae574ba3c74c8d3cb54a75a6002649df', 2108, 38, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-11', 'idn_admin2.geojson', 'https://data.humdata.org/dataset/cod-ab-idn', '15c1c0b449c5be5bd639c3fd39febf188842d026ddf448f7194799835d6f59ca', 149707552, 522, 'CC BY-IGO (atribusi OCHA/BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-12', 'Penduduk, Laju Pertumbuhan Penduduk, Distribusi Persentase Penduduk, Kepadatan Penduduk, Rasio Jenis Kelamin Penduduk Menurut Provinsi, 2022.csv', 'https://www.bps.go.id', '1ab0c34b7355c823b8ef3a9e7aff1949dfd322b516f22332338f1e9bf8883b57', 1539, 34, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-12', 'Penduduk, Laju Pertumbuhan Penduduk, Distribusi Persentase Penduduk, Kepadatan Penduduk, Rasio Jenis Kelamin Penduduk Menurut Provinsi, 2023.csv', 'https://www.bps.go.id', 'd9dea6b42d545b76f5e39ccd953fd22dc8322cb6f0bd50c7ee42fd365b303eef', 1671, 38, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-12', 'Penduduk, Laju Pertumbuhan Penduduk, Distribusi Persentase Penduduk, Kepadatan Penduduk, Rasio Jenis Kelamin Penduduk Menurut Provinsi, 2024.csv', 'https://www.bps.go.id', '8029356ed1ca53f7d1f564c9e22babcf7278a10eba7e1c5ecac273041d0ce771', 1693, 38, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-12', 'Penduduk, Laju Pertumbuhan Penduduk, Distribusi Persentase Penduduk, Kepadatan Penduduk, Rasio Jenis Kelamin Penduduk Menurut Provinsi, 2025.csv', 'https://www.bps.go.id', 'a1c8ca0cf41992d3b7fc49f8a1011a957a022c92d919004487a8bceb901744c7', 1695, 38, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;
INSERT INTO ops.source_file_manifest (source_id, file_name, file_url, sha256, bytes, row_count, license, downloaded_by)
VALUES ('SRC-12', 'Penduduk, Laju Pertumbuhan Penduduk, Distribusi Persentase Penduduk, Kepadatan Penduduk, Rasio Jenis Kelamin Penduduk Menurut Provinsi, 2026.csv', 'https://www.bps.go.id', 'f89686261b627e4f1975b8e80f4e4a7f12e687b4ec6cf2a36600f5227a779791', 1693, 38, 'Data publik BPS (atribusi BPS)', 'Kelompok DE Capstone')
ON CONFLICT (source_id, file_name) DO UPDATE SET
  sha256    = EXCLUDED.sha256,
  bytes     = EXCLUDED.bytes,
  row_count = EXCLUDED.row_count,
  license   = EXCLUDED.license,
  file_url  = EXCLUDED.file_url;

-- -----------------------------------------------------------------------------
-- Berkas yang sudah tidak lagi dipakai tidak boleh tetap tercatat di manifest.
-- Dihapus bersama saat berkas sumbernya ditarik dari folder data.
-- -----------------------------------------------------------------------------
DELETE FROM ops.source_file_manifest
WHERE (source_id, file_name) IN (
  ('SRC-08', 'export.geojson'),
  ('SRC-09', 'sebaran-point-of-presence-pop-layanan-jasa-internet-service-provider-isp_2026-11-13.csv'),
  ('SRC-11', 'idn_admin0.geojson'),
  ('SRC-11', 'idn_admin1.geojson'),
  ('SRC-11', 'idn_admin3.geojson'),
  ('SRC-11', 'idn_admin4.geojson'),
  ('SRC-11', 'idn_adminlines.geojson'),
  ('SRC-11', 'idn_adminpoints.geojson')
);
