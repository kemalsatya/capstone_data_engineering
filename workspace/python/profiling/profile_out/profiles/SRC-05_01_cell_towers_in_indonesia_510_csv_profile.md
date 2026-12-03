### SRC-05 / Cell Towers in Indonesia 510.csv
- Format: csv (reader: csv) | delimiter , | encoding utf-8-sig | 5,071,041 byte
- SHA-256: `cbbede29a721eb4cbccc3f4792b8a6492d062d4ee16cad0e1127cf530fed1fe8`
- Baris: 64,534 | kolom: 14 | baris duplikat penuh: 0
- Uji kunci (radio, net, area, cell): UNIK (0 duplikat, 0 baris ber-null)
- Koordinat (lat, lon): 64,534 valid; 0 di luar bounding box Indonesia kasar; 0 kemungkinan tertukar
- Catatan: File tanpa baris header; nama kolom standar OpenCelliD dipakai.
- Sebaran per tahun, kolom `created` (2015-03-12T07:51:33 s.d. 2026-11-25T11:38:39): 2015:21, 2016:590, 2017:454, 2018:178, 2019:128, 2020:11, 2021:15, 2022:570, 2023:391, 2024:820, 2025:25,870, 2026:35,486
- Sebaran per tahun, kolom `updated` (2025-05-27T01:45:00 s.d. 2026-11-25T11:38:39): 2025:22,152, 2026:42,382

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| radius > 0 m: `1 <= range <= 100000` | range | 64,534 | 0 | 0.00% |  |
| sampel >= 1: `1 <= samples <= +inf` | samples | 64,534 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | radio | radio | text | text | 0.0% | 4 |  |  | LTE (60529); GSM (2139); UMTS (1863); NR (3) | Teknologi radio (GSM, UMTS, LTE, NR) | panjang 2-4 |
| 2 | mcc | mcc | integer | integer | 0.0% | 1 | 510 | 510 | 510 (64534) | Mobile Country Code (510 = Indonesia) | kolom KONSTAN (selalu '510') |
| 3 | net | net | integer | integer | 0.0% | 8 | 1 | 89 | 10 (30191); 1 (17410); 11 (13457); 89 (1733); 9 (1279); 21 (443); 28 … | Mobile Network Code (operator) |  |
| 4 | area | area | integer | integer | 0.0% | 1,419 | 447 | 65272 | 41004; 41003; 51005 | Location/Tracking Area Code |  |
| 5 | cell | cell | integer | integer | 0.0% | 62,458 | 1 | 268277260 | 104991236; 107547908; 107570693 | Cell ID |  |
| 6 | unit | unit | integer | integer | 0.0% | 2 | -1 | 0 | -1 (58325); 0 (6209) | PSC/PCI (-1 = tidak ada) |  |
| 7 | lon | lon | numeric | numeric(10,7) | 0.0% | 27,115 | 95.3205 | 140.7077 | 106.8303; 106.8178; 106.817 | Bujur perkiraan sel | bujur |
| 8 | lat | lat | numeric | numeric(10,7) | 0.0% | 20,422 | -10.893 | 5.8861 | -6.187; -6.1543; -6.1504 | Lintang perkiraan sel | lintang |
| 9 | range | range | integer | integer | 0.0% | 2,771 | 500 | 29535 | 3152; 717; 7953 | Radius perkiraan cakupan (meter) |  |
| 10 | samples | samples | integer | integer | 0.0% | 51 | 1 | 51 | 45; 46; 50 | Jumlah pengukuran yang membentuk posisi |  |
| 11 | changeable | changeable | integer | integer | 0.0% | 1 | 1 | 1 | 1 (64534) | 1 = posisi hasil perhitungan, 0 = posisi dari sumber langsung | kolom KONSTAN (selalu '1') |
| 12 | created | created | epoch_seconds | timestamptz | 0.0% | 52,055 | 2015-03-12T07:51:33 | 2026-11-25T11:38:39 | 1446551984; 1447313858; 1447418083 | Waktu data pertama dibuat (epoch detik) | epoch detik; to_timestamp(kolom) |
| 13 | updated | updated | epoch_seconds | timestamptz | 0.0% | 16,082 | 2025-05-27T01:45:00 | 2026-11-25T11:38:39 | 1754484241; 1755607261; 1754841182 | Waktu data terakhir diperbarui (epoch detik) | epoch detik; to_timestamp(kolom) |
| 14 | averageSignal | averagesignal | integer | integer | 0.0% | 1 | 0 | 0 | 0 (64534) | Rata-rata kekuatan sinyal (0 = tidak ada) | kolom KONSTAN (selalu '0') |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,radio,mcc,net,area,cell,unit,lon,lat,range,samples,changeable,created,updated,averageSignal
1,LTE,510,11,41004,104991236,0,106.8303,-6.187,3152,45,1,1446551984,1754484241,0
2,LTE,510,11,41003,107547908,0,106.8178,-6.1543,717,46,1,1447313858,1755607261,0
3,LTE,510,11,41003,107570693,0,106.817,-6.1504,7953,50,1,1447313858,1754841182,0
4,LTE,510,11,51005,130589958,0,107.6,-6.9456,7998,50,1,1447418083,1755407462,0
28847,LTE,510,1,31206,79706951,-1,106.7387,-6.4064,1000,16,1,1768832240,1793305796,0
12905,LTE,510,1,42068,128628769,-1,108.9271,-6.9071,1580,9,1,1753549831,1782132605,0
50324,LTE,510,1,42124,129000520,-1,110.9204,-7.5582,1000,18,1,1786395278,1786548321,0
```
