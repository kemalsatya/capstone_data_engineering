### SRC-06 / ookla_fixed_2024q4_indonesia.csv
- Format: csv (reader: csv) | delimiter , | encoding utf-8-sig | 72,131,391 byte
- SHA-256: `98fe8473199de1425e8f4e409097a82ed6e3bff09217ef06e702cf3a059673b0`
- Baris: 236,268 | kolom: 16 | baris duplikat penuh: 0
- Uji kunci (quadkey): UNIK (0 duplikat, 0 baris ber-null)
- Koordinat (tile_y, tile_x): 236,268 valid; 0 di luar bounding box Indonesia kasar; 0 kemungkinan tertukar
- Geometri WKT (tile): 17 dari 3,000 titik awal di luar bounding box Indonesia kasar
- Sebaran per tahun, kolom `year` (2024 s.d. 2024): 2024:236,268

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| kecepatan > 0: `1 <= avg_d_kbps <= +inf` | avg_d_kbps | 236,268 | 0 | 0.00% |  |
| kecepatan > 0: `1 <= avg_u_kbps <= +inf` | avg_u_kbps | 236,268 | 0 | 0.00% |  |
| jumlah >= 1: `1 <= tests <= +inf` | tests | 236,268 | 0 | 0.00% |  |
| jumlah >= 1: `1 <= devices <= +inf` | devices | 236,268 | 0 | 0.00% |  |
| latensi >= 0: `0 <= avg_lat_ms <= +inf` | avg_lat_ms | 236,268 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | quadkey | quadkey | text | text | 0.0% | 236,268 | 1322203331332002 | 3110032021000133 | 1322203331332002; 1322203332110310; 1322203332112331 | ID tile (quadkey zoom 16); WAJIB text | ID numerik 16 digit - simpan sebagai text (hindari kehilangan presisi); panjang 16-16; KANDIDAT KUNCI |
| 2 | tile | tile | geometry_wkt | text | 0.0% | 236,268 |  |  | POLYGON((95.537109375 6.00399623358661, 95.5426025390625 6.0039962335… | Poligon tile (WKT, WGS84) | WKT; jadikan geometry(...,4326) di staging bila PostGIS aktif |
| 3 | tile_x | tile_x | numeric | numeric | 0.0% | 6,871 | 95.2213 | 141.4352 | 95.5399; 95.22130000000001; 95.22670000000001 | Bujur centroid tile | maks 14 digit desimal |
| 4 | tile_y | tile_y | numeric | numeric | 0.0% | 3,006 | -11.4073 | 6.4982 | 6.0013; 5.9412; 5.8865 | Lintang centroid tile | maks 18 digit desimal |
| 5 | avg_d_kbps | avg_d_kbps | integer | integer | 0.0% | 101,244 | 6 | 1182832 | 3077; 18472; 248239 | Rata-rata kecepatan unduh (kbps) |  |
| 6 | avg_u_kbps | avg_u_kbps | integer | integer | 0.0% | 81,277 | 1 | 995015 | 528; 7791; 16439 | Rata-rata kecepatan unggah (kbps) |  |
| 7 | avg_lat_ms | avg_lat_ms | integer | integer | 0.0% | 618 | 0 | 1924 | 82; 68; 207 | Rata-rata latensi (ms) | NILAI EKSTREM: min 0 / maks 1924 vs p01-p99 = 3..127 |
| 8 | avg_lat_down_ms | avg_lat_down_ms | integer | integer | 0.7% | 3,823 | 2 | 9991 | 1285; 180; 477 | Latensi saat unduh (ms) |  |
| 9 | avg_lat_up_ms | avg_lat_up_ms | integer | integer | 0.6% | 5,190 | 2 | 9971 | 420; 732; 465 | Latensi saat unggah (ms) |  |
| 10 | tests | tests | integer | integer | 0.0% | 938 | 1 | 7284 | 1; 3; 2 | Jumlah pengujian | NILAI EKSTREM: min 1 / maks 7284 vs p01-p99 = 1..290 |
| 11 | devices | devices | integer | integer | 0.0% | 346 | 1 | 1207 | 1; 3; 2 | Jumlah perangkat unik | NILAI EKSTREM: min 1 / maks 1207 vs p01-p99 = 1..84 |
| 12 | quarter | quarter | integer | integer | 0.0% | 1 | 4 | 4 | 4 (236268) | Kuartal | kolom KONSTAN (selalu '4') |
| 13 | type | type | text | text | 0.0% | 1 |  |  | fixed (236268) | Jenis layanan (fixed) | kolom KONSTAN (selalu 'fixed'); panjang 5-5 |
| 14 | year | year | integer | integer | 0.0% | 1 | 2024 | 2024 | 2024 (236268) | Tahun | kolom KONSTAN (selalu '2024'); tahun |
| 15 | lon | lon | numeric | numeric(10,7) | 0.0% | 6,871 | 95.218505859375 | 141.432495117188 | 95.537109375; 95.218505859375; 95.2239990234375 | Bujur sudut barat laut tile | bujur |
| 16 | lat | lat | numeric | numeric(10,7) | 0.0% | 3,006 | -11.4046488416185 | 6.50089913799596 | 6.00399623358661; 5.94389957942559; 5.88926056013393 | Lintang sudut barat laut tile | lintang |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,quadkey,tile,tile_x,tile_y,avg_d_kbps,avg_u_kbps,avg_lat_ms,avg_lat_down_ms,avg_lat_up_ms,tests,devices,quarter,type,year,lon,lat
1,1322203331332002,"POLYGON((95.537109375 6.00399623358661, 95.5426025390625 6.00399623358",95.5399,6.0013,3077,528,82,1285,420,1,1,4,fixed,2024,95.537109375,6.00399623358661
2,1322203332110310,"POLYGON((95.218505859375 5.94389957942559, 95.2239990234375 5.94389957",95.22130000000001,5.9412,18472,7791,68,180,732,1,1,4,fixed,2024,95.218505859375,5.94389957942559
3,1322203332112331,"POLYGON((95.2239990234375 5.88926056013393, 95.2294921875 5.8892605601",95.22670000000001,5.8865,248239,16439,207,477,465,1,1,4,fixed,2024,95.2239990234375,5.88926056013393
4,1322203332113221,"POLYGON((95.2349853515625 5.88926056013393, 95.240478515625 5.88926056",95.2377,5.8865,6331,1072,5,715,4851,1,1,4,fixed,2024,95.2349853515625,5.88926056013393
67510,3100011101330332,"POLYGON((100.491943359375 -0.302122623346557, 100.497436523438 -0.3021",100.4947,-0.3049,30521,5427,13,,,1,1,4,fixed,2024,100.491943359375,-0.302122623346557
201841,3101013122032001,"POLYGON((122.437133789062 -3.99578051296304, 122.442626953125 -3.99578",122.4399,-3.9985,979,80841,21,,,2,1,4,fixed,2024,122.437133789062,-3.99578051296304
190642,3101001231320230,"POLYGON((116.553955078125 -2.40529905028678, 116.559448242188 -2.40529",116.5567,-2.4080000000000004,3310,233,67,913,389,1,1,4,fixed,2024,116.553955078125,-2.40529905028678
122568,3100130211033100,"POLYGON((108.08349609375 -7.14449884964733, 108.088989257812 -7.144498",108.08619999999999,-7.147200000000001,77139,69530,18,122,540,9,4,4,fixed,2024,108.08349609375,-7.14449884964733
30173,1322320223122011,"POLYGON((101.793823242188 3.03081212266438, 101.79931640625 3.03081212",101.7966,3.0281,98840,41262,5,563,785,9,5,4,fixed,2024,101.793823242188,3.03081212266438
```
