# AI INPUT PACK - bagian 2 dari 3 (profil sumber data capstone SRC-01..SRC-12)

Dibuat oleh profile_sources.py v3.0. Semua angka berasal dari file sumber nyata, bukan asumsi.

Cara membaca: 'Tipe terdeteksi' = heuristik dari data; 'Tipe PG (usulan)' hanya usulan staging; 'KANDIDAT KUNCI' = unik dan tidak null (belum tentu business key); 'Aturan domain' = USULAN batas wajar yang diukur pada data (bukan keputusan); 'Definisi' dari kamus resmi bila ada, selain itu dari analisis.

## SRC-07 - Global Power Plant Database v1.3.0 (WRI)
- Sumber: https://datasets.wri.org/dataset/globalpowerplantdatabase
- Lisensi: CC BY 4.0
- Grain: titik: 1 baris = 1 pembangkit (global; saring country = IDN)
- Status kesiapan: **READY**
- Pemeriksaan kolom yang diharapkan: negara: ADA; ID pembangkit: ADA; kapasitas MW: ADA; lintang: ADA; bujur: ADA; bahan bakar: ADA

### SRC-07 / global_power_plant_database.csv
- Format: csv (reader: csv) | delimiter , | encoding utf-8-sig | 11,973,385 byte
- SHA-256: `4b1f93e0fd93664f18684d9b05d0a52ed9658c6a8cf0d21ff2520791379ba7fc`
- Baris: 178 | kolom: 36 | baris duplikat penuh: 0
- Uji kunci (gppd_idnr): UNIK (0 duplikat, 0 baris ber-null)
- Koordinat (latitude, longitude): 178 valid; 0 di luar bounding box Indonesia kasar; 0 kemungkinan tertukar
- Catatan: Disaring country = IDN: 34,936 -> 178 baris (sisanya di luar cakupan proyek).
- Sebaran per tahun, kolom `commissioning_year` (1998 s.d. 2017): 1998:1, 1999:1, 2006:1, 2009:1, 2011:2, 2012:2, 2014:1, 2015:5, 2016:3, 2017:3

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| kapasitas 1-20000 MW: `1 <= capacity_mw <= 20000` | capacity_mw | 178 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | country | country | text | text | 0.0% | 1 |  |  | IDN (178) |  | kolom KONSTAN (selalu 'IDN'); panjang 3-3 |
| 2 | country_long | country_long | text | text | 0.0% | 1 |  |  | Indonesia (178) |  | kolom KONSTAN (selalu 'Indonesia'); panjang 9-9 |
| 3 | name | name | text | text | 0.0% | 178 |  |  | Amamapare Port power station; Ampenan; Amurang power station |  | panjang 4-41; KANDIDAT KUNCI |
| 4 | gppd_idnr | gppd_idnr | text | text | 0.0% | 178 |  |  | WRI1075798; WRI1000736; WRI1075799 |  | panjang 10-10; KANDIDAT KUNCI |
| 5 | capacity_mw | capacity_mw | numeric | numeric | 0.0% | 127 | 1.0 | 5355.0 | 195.0; 56.284; 60.0 |  | maks 3 digit desimal |
| 6 | latitude | latitude | numeric | numeric(10,7) | 0.0% | 132 | -10.1667 | 4.1196 | -4.8278; -8.5667; 1.1825 |  | lintang |
| 7 | longitude | longitude | numeric | numeric(10,7) | 0.0% | 131 | 96.1972 | 136.8391 | 136.8391; 116.0667; 124.4806 |  | bujur |
| 8 | primary_fuel | primary_fuel | text | text | 0.0% | 5 |  |  | Coal (70); Hydro (41); Gas (41); Oil (16); Geothermal (10) |  | panjang 3-10 |
| 9 | other_fuel1 | other_fuel1 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 10 | other_fuel2 | other_fuel2 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 11 | other_fuel3 | other_fuel3 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 12 | commissioning_year | commissioning_year | integer | integer | 88.8% | 10 | 1998 | 2017 | 2015.0 (5); 2017.0 (3); 2016.0 (3); 2012.0 (2); 2011.0 (2); 1998.0 (1… |  | tahun |
| 13 | owner | owner | text | text | 0.0% | 96 |  |  | PT Puncakjaya Power; PLN - West Nusa Tenggara Regional Unit/NTB; PLN |  | 1 nilai berbeda hanya karena huruf besar/kecil/spasi; panjang 3-111 |
| 14 | source | source | text | text | 0.0% | 2 |  |  | Indonesia Power Generation (158); GCPT (20) |  | panjang 4-26 |
| 15 | url | url | text | text | 0.0% | 2 |  |  | https://repit.wordpress.com/ (158); https://endcoal.org/global-coal-p… |  | panjang 28-46 |
| 16 | geolocation_source | geolocation_source | text | text | 0.0% | 4 |  |  | CARMA (88); WRI (40); GEODB (30); GCPT (20) |  | panjang 3-5 |
| 17 | wepp_id | wepp_id | integer | integer | 34.3% | 88 | 1010414 | 1102412 | 1026032; 1076093; 1026035 |  |  |
| 18 | year_of_capacity_data | year_of_capacity_data | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 19 | generation_gwh_2013 | generation_gwh_2013 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 20 | generation_gwh_2014 | generation_gwh_2014 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 21 | generation_gwh_2015 | generation_gwh_2015 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 22 | generation_gwh_2016 | generation_gwh_2016 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 23 | generation_gwh_2017 | generation_gwh_2017 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 24 | generation_gwh_2018 | generation_gwh_2018 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 25 | generation_gwh_2019 | generation_gwh_2019 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 26 | generation_data_source | generation_data_source | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 27 | estimated_generation_gwh_2013 | estimated_generation_gwh_2013 | numeric | numeric | 77.0% | 40 | 2.83 | 3426.09 | 614.23; 423.60; 338.09 |  | maks 2 digit desimal |
| 28 | estimated_generation_gwh_2014 | estimated_generation_gwh_2014 | numeric | numeric | 77.0% | 41 | 2.23 | 2354.32 | 443.82; 334.58; 252.07 |  | maks 2 digit desimal |
| 29 | estimated_generation_gwh_2015 | estimated_generation_gwh_2015 | numeric | numeric | 77.0% | 41 | 2.96 | 3099.69 | 523.30; 350.67; 306.96 |  | maks 2 digit desimal |
| 30 | estimated_generation_gwh_2016 | estimated_generation_gwh_2016 | numeric | numeric | 77.0% | 41 | 3.02 | 3272.44 | 555.94; 415.34; 344.30 |  | maks 2 digit desimal |
| 31 | estimated_generation_gwh_2017 | estimated_generation_gwh_2017 | numeric | numeric | 5.6% | 139 | 3.01 | 29141.78 | 1061.18; 101.59; 326.51 |  | maks 2 digit desimal |
| 32 | estimated_generation_note_2013 | estimated_generation_note_2013 | text | text | 0.0% | 2 |  |  | NO-ESTIMATION (137); HYDRO-V1 (41) |  | panjang 8-13 |
| 33 | estimated_generation_note_2014 | estimated_generation_note_2014 | text | text | 0.0% | 2 |  |  | NO-ESTIMATION (137); HYDRO-V1 (41) |  | panjang 8-13 |
| 34 | estimated_generation_note_2015 | estimated_generation_note_2015 | text | text | 0.0% | 2 |  |  | NO-ESTIMATION (137); HYDRO-V1 (41) |  | panjang 8-13 |
| 35 | estimated_generation_note_2016 | estimated_generation_note_2016 | text | text | 0.0% | 2 |  |  | NO-ESTIMATION (137); HYDRO-V1 (41) |  | panjang 8-13 |
| 36 | estimated_generation_note_2017 | estimated_generation_note_2017 | text | text | 0.0% | 3 |  |  | CAPACITY-FACTOR-V1 (127); HYDRO-V1 (41); NO-ESTIMATION (10) |  | panjang 8-18 |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,country,country_long,name,gppd_idnr,capacity_mw,latitude,longitude,primary_fuel,other_fuel1,other_fuel2,other_fuel3,commissioning_year,owner,source,url,geolocation_source,wepp_id,year_of_capacity_data,generation_gwh_2013,generation_gwh_2014,generation_gwh_2015,generation_gwh_2016,generation_gwh_2017,generation_gwh_2018,generation_gwh_2019,generation_data_source,estimated_generation_gwh_2013,estimated_generation_gwh_2014,estimated_generation_gwh_2015,estimated_generation_gwh_2016,estimated_generation_gwh_2017,estimated_generation_note_2013,estimated_generation_note_2014,estimated_generation_note_2015,estimated_generation_note_2016,estimated_generation_note_2017
1,IDN,Indonesia,Amamapare Port power station,WRI1075798,195.0,-4.8278,136.8391,Coal,,,,1998.0,PT Puncakjaya Power,GCPT,https://endcoal.org/global-coal-plant-tracker/,GCPT,,,,,,,,,,,,,,,1061.18,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,CAPACITY-FACTOR-V1
2,IDN,Indonesia,Ampenan,WRI1000736,56.284,-8.5667,116.0667,Oil,,,,,PLN - West Nusa Tenggara Regional Unit/NTB,Indonesia Power Generation,https://repit.wordpress.com/,CARMA,1026032,,,,,,,,,,,,,,101.59,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,CAPACITY-FACTOR-V1
3,IDN,Indonesia,Amurang power station,WRI1075799,60.0,1.1825,124.4806,Coal,,,,2012.0,PLN,GCPT,https://endcoal.org/global-coal-plant-tracker/,GCPT,,,,,,,,,,,,,,,326.51,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,CAPACITY-FACTOR-V1
4,IDN,Indonesia,Asahan I,WRI1000737,180.0,2.5113,99.2590,Hydro,,,,,PT Bajradaya Sentranusa (China Huadian Corporation 70% + PJB 26.5%+Nus,Indonesia Power Generation,https://repit.wordpress.com/,WRI,1076093,,,,,,,,,,614.23,443.82,523.30,555.94,592.43,HYDRO-V1,HYDRO-V1,HYDRO-V1,HYDRO-V1,HYDRO-V1
18,IDN,Indonesia,Darajat 1,WRI1000750,55.0,-7.2173,107.7394,Geothermal,,,,,PLN – Indonesia Power,Indonesia Power Generation,https://repit.wordpress.com/,WRI,,,,,,,,,,,,,,,,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION
19,IDN,Indonesia,Darajat 2  3,WRI1000751,215.0,-7.2173,107.7394,Geothermal,,,,,PT. Chevron Geothermal Darajat  Ltd,Indonesia Power Generation,https://repit.wordpress.com/,WRI,,,,,,,,,,,,,,,,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION
148,IDN,Indonesia,Perawang Mill power station,WRI1075814,755.0,0.6893,101.6191,Coal,,,,2009.0,PT Indah Kiat Pulp & Paper,GCPT,https://endcoal.org/global-coal-plant-tracker/,GCPT,,,,,,,,,,,,,,,4108.69,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,CAPACITY-FACTOR-V1
37,IDN,Indonesia,Kracak/saguling,WRI1000776,18.9,-6.9039,107.6186,Hydro,,,,,PLN - PT. Indonesia Power,Indonesia Power Generation,https://repit.wordpress.com/,CARMA,1026135,,,,,,,,,,69.59,64.51,62.95,74.85,64.25,HYDRO-V1,HYDRO-V1,HYDRO-V1,HYDRO-V1,HYDRO-V1
168,IDN,Indonesia,Tanjung Awar-Awar power station,WRI1075817,700.0,-6.8105,111.9955,Coal,,,,2012.0,PT PLN Persero,GCPT,https://endcoal.org/global-coal-plant-tracker/,GCPT,,,,,,,,,,,,,,,3809.38,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,NO-ESTIMATION,CAPACITY-FACTOR-V1
```

## SRC-08 - OpenStreetMap gardu induk (Overpass Turbo export)
- Sumber: https://overpass-turbo.eu
- Lisensi: ODbL (atribusi (c) OpenStreetMap contributors)
- Grain: titik pusat: 1 elemen OSM (node/way/relation) bertag power=substation
- Status kesiapan: **READY**
- Pemeriksaan kolom yang diharapkan: id elemen: ADA; tag power: ADA; tag voltage: ADA; operator: ADA

### SRC-08 / Gardu Induk dan Elektrik.csv
- Format: csv (reader: csv) | delimiter , | encoding utf-8-sig | 720,104 byte
- SHA-256: `a8f597d8fc53d08f5bc57a56964fac25ffe4576fb5696c49c72d4d69f8156eaa`
- Baris: 2,823 | kolom: 75 | baris duplikat penuh: 0
- Uji kunci (id): UNIK (0 duplikat, 0 baris ber-null)
- Koordinat (latitude, longitude): 2,823 valid; 0 di luar bounding box Indonesia kasar; 0 kemungkinan tertukar
- Geometri WKT (geometry_wkt): 0 dari 2,823 titik awal di luar bounding box Indonesia kasar
- voltage: terisi 1,099 dari 2,823 (39%); angka tunggal 982; multi-nilai ';' 116; format lain 1
- voltage maks per gardu: >=150 kV 961; 70-149 kV 122; <70 kV 15; tak terbaca 1
- operator: 34 variasi penulisan; teratas: Perusahaan Listrik Negara (1210), PT Perusahaan Listrik Negara (598), PLN (586), Pertamina Hulu Rokan (32)
- Sebaran per tahun, kolom `check_date` (2026-08-08 s.d. 2026-08-08): 2026:1

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | id | id | text | text | 0.0% | 2,823 |  |  | node/1384091927; node/1588591974; node/1743289266 | ID elemen OSM (tipe/id) | panjang 12-17; KANDIDAT KUNCI |
| 2 | @id | id_2 | text | text | 0.0% | 2,823 |  |  | node/1384091927; node/1588591974; node/1743289266 | ID elemen OSM (tipe/id) | panjang 12-17; KANDIDAT KUNCI |
| 3 | M:hazard_prone | m_hazard_prone | boolean | boolean | 99.9% | 1 |  |  | no (2) |  |  |
| 4 | access:roof | access_roof | boolean | boolean | 98.5% | 2 |  |  | no (41); yes (2) |  |  |
| 5 | addr:city | addr_city | text | text | 48.5% | 12 |  |  | DKI Jakarta (1407); Semarang (29); Surabaya (9); Kulon Progo (1); Pan… |  | panjang 6-20 |
| 6 | addr:country | addr_country | text | text | 100.0% | 1 |  |  | ID (1) |  | panjang 2-2 |
| 7 | addr:full | addr_full | text | text | 56.5% | 1,109 |  |  | Jalan Dermaga Muara Angke; Jalan Pluit Karang Asri I; Jalan Ciliwung |  | 2 nilai berbeda hanya karena huruf besar/kecil/spasi; panjang 7-122 |
| 8 | addr:housenumber | addr_housenumber | integer | integer | 99.9% | 3 | 1 | 102 | 29 (1); 1 (1); 102 (1) |  |  |
| 9 | addr:postcode | addr_postcode | integer | integer | 99.8% | 5 | 11460 | 57772 | 11460 (1); 57772 (1); 24353 (1); 46211 (1); 25217 (1) |  |  |
| 10 | addr:street | addr_street | text | text | 99.7% | 9 |  |  | Jalan Ke Namorih (1); Jalan Jelambar Selatan XVII E (1); Jl. Perigi I… |  | panjang 9-29 |
| 11 | addr:subdistrict | addr_subdistrict | text | text | 100.0% | 1 |  |  | Ciamis (1) |  | panjang 6-6 |
| 12 | alt_name | alt_name | text | text | 99.4% | 16 |  |  | Transformator (1); Gardu Induk Tegangan Ekstra Tinggi Mandirancan (1)… |  | panjang 9-98 |
| 13 | amenity | amenity | text | text | 100.0% | 1 |  |  | playground (1) |  | panjang 10-10 |
| 14 | backup_generator | backup_generator | boolean | boolean | 98.4% | 2 |  |  | no (35); yes (11) |  |  |
| 15 | barrier | barrier | text | text | 99.1% | 3 |  |  | fence (19); wall (4); yes (2) |  | panjang 3-5 |
| 16 | building | building | text | text | 45.3% | 12 |  |  | power_substation (1412); yes (75); service (42); house (4); industria… |  | panjang 2-16 |
| 17 | building:condition | building_condition | text | text | 99.6% | 3 |  |  | good (7); poor (2); Baik (1) |  | panjang 4-4 |
| 18 | building:levels | building_levels | integer | integer | 99.5% | 3 | 1 | 3 | 1 (12); 3 (1); 2 (1) |  |  |
| 19 | building:material | building_material | text | text | 100.0% | 1 |  |  | brick (1) |  | panjang 5-5 |
| 20 | building:roof | building_roof | text | text | 100.0% | 1 |  |  | concrete (1) |  | panjang 8-8 |
| 21 | building:structure | building_structure | text | text | 100.0% | 1 |  |  | unreinforced_masonry (1) |  | panjang 20-20 |
| 22 | building:use | building_use | text | text | 100.0% | 1 |  |  | education (1) |  | panjang 9-9 |
| 23 | building:walls | building_walls | text | text | 100.0% | 1 |  |  | brick (1) |  | panjang 5-5 |
| 24 | cables | cables | integer | integer | 99.9% | 2 | 2 | 6 | 6 (1); 2 (1) |  |  |
| 25 | capacity | capacity | text | text | 100.0% | 1 |  |  | 20 kv (1) |  | panjang 5-5 |
| 26 | check_date | check_date | date | date | 100.0% | 1 | 2026-08-08 | 2026-08-08 | 2026-08-08 |  |  |
| 27 | description | description | text | text | 99.9% | 2 |  |  | Public Park (1); Restaurant (1) |  | panjang 10-11 |
| 28 | design | design | text | text | 100.0% | 1 |  |  | three-level (1) |  | panjang 11-11 |
| 29 | designation | designation | text | text | 99.9% | 3 |  |  | GI Hittu (1); tower GSM (1); Gardu Induk PLN Pendem (1) |  | panjang 8-22 |
| 30 | fixme | fixme | text | text | 99.6% | 7 |  |  | name,operator,frequency,voltage (3); name,operator,voltage,frequency … |  | panjang 6-31 |
| 31 | frequency | frequency | integer | integer | 97.3% | 2 | 50 | 60 | 50 (43); 60 (34) |  |  |
| 32 | gas_insulated | gas_insulated | boolean | boolean | 98.9% | 1 |  |  | yes (30) |  |  |
| 33 | generator:source | generator_source | text | text | 100.0% | 1 |  |  | solar (1) |  | panjang 5-5 |
| 34 | height | height | integer | integer | 99.8% | 4 | 3 | 9 | 3 (2); 6 (1); 9 (1); 4 (1) |  |  |
| 35 | landuse | landuse | text | text | 99.9% | 1 |  |  | industrial (3) |  | panjang 10-10 |
| 36 | layer | layer | integer | integer | 99.9% | 2 | -1 | 1 | 1 (1); -1 (1) |  |  |
| 37 | leisure | leisure | text | text | 100.0% | 1 |  |  | park (1) |  | panjang 4-4 |
| 38 | location | location | text | text | 62.0% | 2 |  |  | outdoor (954); indoor (120) |  | panjang 6-7 |
| 39 | man_made | man_made | text | text | 100.0% | 1 |  |  | works (1) |  | panjang 5-5 |
| 40 | name | name | text | text | 14.1% | 2,358 |  |  | GI Hittu; Kantor Layanan PLN Unit Kopang; PLN Temon | Nama gardu | 4 nilai berbeda hanya karena huruf besar/kecil/spasi; panjang 2-71 |
| 41 | name:en | name_en | text | text | 99.9% | 2 |  |  | Trisakti Substation (1); Bangkanai Substation (1) |  | panjang 19-20 |
| 42 | name:id | name_id | text | text | 99.9% | 3 |  |  | Gardu Induk Mariana (1); Gardu Induk Dumai (1); Travo KT 137 Gardu Be… |  | panjang 17-24 |
| 43 | name:ms | name_ms | text | text | 100.0% | 1 |  |  | Travo KT 137 Gardu Beton (1) |  | panjang 24-24 |
| 44 | not:operator:wikidata | not_operator_wikidata | text | text | 99.9% | 1 |  |  | Q4201636 (4) |  | panjang 8-8 |
| 45 | note | note | text | text | 99.9% | 3 |  |  | Public Park (1); 20.000 Volt (1); Dusun 2; RT 17 (1) |  | panjang 11-14 |
| 46 | office | office | text | text | 99.9% | 2 |  |  | public_service_provider (1); company (1) |  | panjang 7-23 |
| 47 | official_name | official_name | text | text | 99.8% | 5 |  |  | Gardu Induk 150 kV dan 70 kV Sengkaling (1); Gardu Induk Tegangan Eks… |  | panjang 39-48 |
| 48 | opening_date | opening_date | integer | integer | 100.0% | 1 | 2026 | 2026 | 2026 (1) |  |  |
| 49 | opening_hours | opening_hours | text | text | 99.9% | 2 |  |  | 24/7 (1); Mo-Su 09:00-18:00 (1) |  | panjang 4-17 |
| 50 | operator | operator | text | text | 12.6% | 34 |  |  | Perusahaan Listrik Negara (1210); PT Perusahaan Listrik Negara (598);… | Operator (variasi penulisan PLN) | 1 nilai berbeda hanya karena huruf besar/kecil/spasi; panjang 3-48 |
| 51 | operator:short | operator_short | text | text | 58.1% | 2 |  |  | PLN (1182); EDF (1) |  | panjang 3-3 |
| 52 | operator:wikidata | operator_wikidata | text | text | 58.0% | 2 |  |  | Q4201636 (1184); Q274591 (1) |  | panjang 7-8 |
| 53 | operator:wikipedia | operator_wikipedia | text | text | 94.6% | 1 |  |  | id:Perusahaan Listrik Negara (153) |  | panjang 28-28 |
| 54 | phone | phone | text | text | 99.9% | 2 |  |  | +62 265 772690 (1); +62 356 322101 (1) |  | panjang 14-14 |
| 55 | power | power | text | text | 0.0% | 1 |  |  | substation (2823) | Tag power (selalu substation pada ekspor ini) | kolom KONSTAN (selalu 'substation'); panjang 10-10 |
| 56 | power_supply | power_supply | text | text | 100.0% | 1 |  |  | 120 MVA (1) |  | panjang 7-7 |
| 57 | public_service_provider:type_idn | public_service_provider_type_idn | text | text | 100.0% | 1 |  |  | pln (1) |  | panjang 3-3 |
| 58 | rating | rating | text | text | 89.7% | 63 |  |  | kV; KV; Kilovolt |  | 4 nilai berbeda hanya karena huruf besar/kecil/spasi; panjang 1-13 |
| 59 | ref | ref | text | text | 98.7% | 37 |  |  | PLN (2); GARDU PLN (1); UNGR (1); BRJ (1); BTRTI (1); PSGRN (1); GLNU… |  | panjang 2-12 |
| 60 | roof:levels | roof_levels | integer | integer | 99.9% | 1 | 1 | 1 | 1 (2) |  |  |
| 61 | roof:material | roof_material | text | text | 99.9% | 1 |  |  | roof_tiles (2) |  | panjang 10-10 |
| 62 | roof:orientation | roof_orientation | text | text | 99.9% | 1 |  |  | along (2) |  | panjang 5-5 |
| 63 | roof:shape | roof_shape | text | text | 99.8% | 2 |  |  | flat (3); gabled (2) |  | panjang 4-6 |
| 64 | shelter_type | shelter_type | text | text | 100.0% | 1 |  |  | building (1) |  | panjang 8-8 |
| 65 | short_name | short_name | text | text | 99.4% | 18 |  |  | GI Kayutangi (1); GI Barikin (1); GI Tanjung (1); GI Amuntai (1); GI … |  | panjang 7-28 |
| 66 | source | source | text | text | 47.3% | 13 |  |  | HOT_InAWARESurvey_2017 (1404); HOT_InAWARESurvey_2018 (29); Bing (19)… |  | 2 nilai berbeda hanya karena huruf besar/kecil/spasi; panjang 4-38 |
| 67 | start_date | start_date | integer | integer | 100.0% | 1 | 2022 | 2022 | 2022 (1) |  |  |
| 68 | substation | substation | text | text | 15.1% | 10 |  |  | distribution (1575); transmission (691); minor_distribution (90); tra… | Jenis gardu (transmission, distribution, minor_distribution, ...) | panjang 3-26 |
| 69 | type | type | text | text | 99.9% | 1 |  |  | multipolygon (3) |  | panjang 12-12 |
| 70 | utility | utility | text | text | 98.7% | 1 |  |  | power (37) |  | panjang 5-5 |
| 71 | voltage | voltage | text | text | 61.1% | 21 |  |  | 150000 (816); 70000 (95); 150000;20000 (32); 150000;70000 (30); 11500… | Tegangan dalam volt; dapat multi-nilai dipisah ';' | panjang 3-20 |
| 72 | @geometry | geometry | text | text | 0.0% | 1 |  |  | center (2823) |  | kolom KONSTAN (selalu 'center'); panjang 6-6 |
| 73 | longitude | longitude | numeric | numeric(10,7) | 0.0% | 2,823 | 95.3426542 | 140.7903099 | 118.3359346; 117.1155996; 128.163002 | Bujur titik pusat | bujur |
| 74 | latitude | latitude | numeric | numeric(10,7) | 0.0% | 2,823 | -10.2384623 | 5.6412332 | -8.4710076; -0.5037041; -3.704968 | Lintang titik pusat | lintang |
| 75 | geometry_wkt | geometry_wkt | geometry_wkt | text | 0.0% | 2,823 |  |  | POINT (118.335935 -8.471008); POINT (117.1156 -0.503704); POINT (128.… | Geometri titik pusat (WKT) | WKT; jadikan geometry(...,4326) di staging bila PostGIS aktif |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,id,@id,M:hazard_prone,access:roof,addr:city,addr:country,addr:full,addr:housenumber,addr:postcode,addr:street,addr:subdistrict,alt_name,amenity,backup_generator,barrier,building,building:condition,building:levels,building:material,building:roof,building:structure,building:use,building:walls,cables,capacity,check_date,description,design,designation,fixme,frequency,gas_insulated,generator:source,height,landuse,layer,leisure,location,man_made,name
1,node/1384091927,node/1384091927,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,
2,node/1588591974,node/1588591974,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,works,
3,node/1743289266,node/1743289266,,,,,,,,,,,,,,,,,,,,,,,,,,,GI Hittu,,,,,,,,,,,GI Hittu
4,node/1743299984,node/1743299984,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,
6,node/1897670417,node/1897670417,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,
718,way/497570474,way/497570474,,,DKI Jakarta,,Jalan Veteran,,,,,,,,,power_substation,,,,,,,,,,,,,,,,,,,,,,,,P3B
2121,way/756074086,way/756074086,,,,,,,,,,,,,,,,,,,,,,,,,,,,,50,,,,,,,outdoor,,
1691,way/526627984,way/526627984,,,DKI Jakarta,,Jalan Summagung III,,,,,,,,,power_substation,,,,,,,,,,,,,,,,,,,,,,,,KG 154
```

## SRC-09 - Sebaran PoP ISP (Komdigi)
- Sumber: https://datahub.komdigi.go.id/public/detail-data/173
- Lisensi: Data publik (atribusi Komdigi)
- Grain: provinsi x tahun
- Status kesiapan: **READY**
- Pemeriksaan kolom yang diharapkan: provinsi: ADA; jumlah PoP: ADA; tahun: ADA

### SRC-09 / sebaran-point-of-presence-pop-layanan-jasa-internet-service-provider-isp_2026-12-01.csv
- Format: csv (reader: csv) | delimiter , | encoding utf-8-sig | 1,842 byte
- SHA-256: `dc50bd60bee47916822c5c8312e81ebe0eb97b293bd0a312595a4e5ab9985383`
- Baris: 34 | kolom: 4 | baris duplikat penuh: 0
- Uji kunci (Provinsi, Tahun): UNIK (0 duplikat, 0 baris ber-null)
- Sebaran per tahun, kolom `Tahun` (2024 s.d. 2024): 2024:34

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| jumlah >= 0: `0 <= Sebaran PoP ISP <= +inf` | Sebaran PoP ISP | 34 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Provinsi | provinsi | text | text | 0.0% | 34 |  |  | Aceh (1); Bali (1); Banten (1); Bengkulu (1); Gorontalo (1); DKI Jaka… | Nama provinsi (34 provinsi; penamaan sebelum pemekaran Papua) | panjang 4-25; KANDIDAT KUNCI |
| 2 | Sebaran PoP ISP | sebaran_pop_isp | integer | integer | 0.0% | 32 | 3 | 1175 | 13 (2); 23 (2); 45 (1); 205 (1); 362 (1); 17 (1); 489 (1); 49 (1) | Jumlah Point of Presence ISP |  |
| 3 | Tahun | tahun | integer | integer | 0.0% | 1 | 2024 | 2024 | 2024 (34) | Tahun data | kolom KONSTAN (selalu '2024'); tahun |
| 4 | Source | source | text | text | 0.0% | 1 |  |  | https://datahub.komdigi.go.id (34) | URL sumber (konstan) | kolom KONSTAN (selalu 'https://datahub.komdigi.go.id'); panjang 29-29 |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,Provinsi,Sebaran PoP ISP,Tahun,Source
1,Aceh,45,2024,https://datahub.komdigi.go.id
2,Bali,205,2024,https://datahub.komdigi.go.id
3,Banten,362,2024,https://datahub.komdigi.go.id
4,Bengkulu,13,2024,https://datahub.komdigi.go.id
21,Nusa Tenggara Barat,96,2024,https://datahub.komdigi.go.id
```

## SRC-10 - Komponen Penyusun Indeks Kualitas Lingkungan Hidup (BPS)
- Sumber: https://www.bps.go.id
- Lisensi: Data publik BPS (atribusi BPS)
- Grain: provinsi x tahun (satu file per tahun; komponen sebagai kolom)
- Status kesiapan: **CHECK**
  - [rentang waktu] Rentang aktual 2021-2024 tidak mencakup rentang yang diklaim proposal (2019-2024).
- Pemeriksaan kolom yang diharapkan: provinsi: ADA; tahun: ADA; indeks kualitas air: ADA

### SRC-10 / Komponen Penyusun Indeks Kualitas Lingkungan Hidup Menurut Provinsi, 2021.csv
- Format: csv (reader: bps) | 2,038 byte
- SHA-256: `5852fc451eb750b86c48ec6365d5584766d8f3d7719192747bfdeab4069fcaba`
- Baris: 38 | kolom: 8 | baris duplikat penuh: 0
- Uji kunci (provinsi, tahun): UNIK (0 duplikat, 0 baris ber-null)
- Catatan: Kolom tahun diturunkan dari baris header 4.
- Catatan: 1 baris total nasional (INDONESIA) dilewati; bukan data wilayah.
- Catatan: Header memakai baris 3, 4; data baris 5-43.
- Sebaran per tahun, kolom `tahun` (2021 s.d. 2021): 2021:38

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| indeks 0-100: `0 <= Indeks Kualitas Udara <= 100` | Indeks Kualitas Udara | 34 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Air <= 100` | Indeks Kualitas Air | 34 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Tutupan Lahan (IKTL) <= 100` | Indeks Kualitas Tutupan Lahan (IKTL) | 34 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Lahan (IKL) <= 100` | Indeks Kualitas Lahan (IKL) | 34 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Ekosistem Gambut (IKEG) <= 1…` | Indeks Kualitas Ekosistem Gambut (IKEG) | 19 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Air Laut (IKAL) <= 100` | Indeks Kualitas Air Laut (IKAL) | 34 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | provinsi | provinsi | text | text | 0.0% | 38 |  |  | ACEH (1); SUMATERA UTARA (1); SUMATERA BARAT (1); RIAU (1); JAMBI (1)… | Nama provinsi (HURUF BESAR; 38 provinsi) | panjang 4-20; KANDIDAT KUNCI |
| 2 | Indeks Kualitas Udara | indeks_kualitas_udara | numeric | numeric | 0.0% | 34 | 66.52 | 95.6 | 89.63; 89.55; 90.22 | Komponen IKLH: indeks kualitas udara (0-100) | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 3 | Indeks Kualitas Air | indeks_kualitas_air | numeric | numeric | 0.0% | 35 | 43.09 | 58.37 | 57.14; 53.72; 52.55 | Komponen IKLH: indeks kualitas air sungai/permukaan (0-100); bukan ukuran ketersediaan air | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 4 | Indeks Kualitas Tutupan Lahan (IKTL) | indeks_kualitas_tutupan_lahan_iktl | numeric | numeric | 0.0% | 33 | 26.25 | 100.0 | 76.63; 48.89; 66.29 | Komponen IKLH: tutupan lahan (0-100) | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 5 | Indeks Kualitas Lahan (IKL) | indeks_kualitas_lahan_ikl | numeric | numeric | 0.0% | 34 | 26.25 | 100.0 | 76.52; 48.84; 66.24 | Komponen IKLH: kualitas lahan (0-100) | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 6 | Indeks Kualitas Ekosistem Gambut (IKEG) | indeks_kualitas_ekosistem_gambut_ikeg | numeric | numeric | 0.0% | 19 | 46.27 | 96.97 | 71.45; 46.27; 51.97 | Komponen IKLH: ekosistem gambut (0-100); '-' = provinsi tanpa gambut | 19 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 7 | Indeks Kualitas Air Laut (IKAL) | indeks_kualitas_air_laut_ikal | numeric | numeric | 0.0% | 34 | 70.34 | 87.55 | 76.51; 81.43; 83.75 | Komponen IKLH: air laut (0-100); '-' = tidak ada pengukuran | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 8 | tahun | tahun | integer | integer | 0.0% | 1 | 2021 | 2021 | 2021 (38) | Tahun (diturunkan dari baris header) | kolom KONSTAN (selalu '2021'); tahun |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,provinsi,Indeks Kualitas Udara,Indeks Kualitas Air,Indeks Kualitas Tutupan Lahan (IKTL),Indeks Kualitas Lahan (IKL),Indeks Kualitas Ekosistem Gambut (IKEG),Indeks Kualitas Air Laut (IKAL),tahun
1,ACEH,89.63,57.14,76.63,76.52,71.45,76.51,2021
2,SUMATERA UTARA,89.55,53.72,48.89,48.84,46.27,81.43,2021
3,SUMATERA BARAT,90.22,52.55,66.29,66.24,51.97,83.75,2021
4,RIAU,90.13,52.25,51.4,50.22,72.21,77.73,2021
10,KEP. RIAU,90.91,55.15,60.48,60.39,63.34,75.68,2021
22,KALIMANTAN SELATAN,89.15,54.75,50.48,50.26,56.47,76.45,2021
```

### SRC-10 / Komponen Penyusun Indeks Kualitas Lingkungan Hidup Menurut Provinsi, 2022.csv
- Format: csv (reader: bps) | 2,031 byte
- SHA-256: `bc105c9ddf344f82b6c7cbf7e4ed24c1d2a576fb22848f4522ed22a1c0d3b780`
- Baris: 38 | kolom: 8 | baris duplikat penuh: 0
- Uji kunci (provinsi, tahun): UNIK (0 duplikat, 0 baris ber-null)
- Catatan: Kolom tahun diturunkan dari baris header 4.
- Catatan: 1 baris total nasional (INDONESIA) dilewati; bukan data wilayah.
- Catatan: Header memakai baris 3, 4; data baris 5-43.
- Sebaran per tahun, kolom `tahun` (2022 s.d. 2022): 2022:38

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| indeks 0-100: `0 <= Indeks Kualitas Udara <= 100` | Indeks Kualitas Udara | 34 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Air <= 100` | Indeks Kualitas Air | 34 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Tutupan Lahan (IKTL) <= 100` | Indeks Kualitas Tutupan Lahan (IKTL) | 34 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Lahan (IKL) <= 100` | Indeks Kualitas Lahan (IKL) | 34 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Ekosistem Gambut (IKEG) <= 1…` | Indeks Kualitas Ekosistem Gambut (IKEG) | 19 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Air Laut (IKAL) <= 100` | Indeks Kualitas Air Laut (IKAL) | 34 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | provinsi | provinsi | text | text | 0.0% | 38 |  |  | ACEH (1); SUMATERA UTARA (1); SUMATERA BARAT (1); RIAU (1); JAMBI (1)… | Nama provinsi (HURUF BESAR; 38 provinsi) | panjang 4-20; KANDIDAT KUNCI |
| 2 | Indeks Kualitas Udara | indeks_kualitas_udara | numeric | numeric | 0.0% | 35 | 68.06 | 95.79 | 90.62; 89.69; 90.65 | Komponen IKLH: indeks kualitas udara (0-100) | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 3 | Indeks Kualitas Air | indeks_kualitas_air | numeric | numeric | 0.0% | 35 | 39.31 | 62.0 | 60.41; 61.2; 55.64 | Komponen IKLH: indeks kualitas air sungai/permukaan (0-100); bukan ukuran ketersediaan air | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 4 | Indeks Kualitas Tutupan Lahan (IKTL) | indeks_kualitas_tutupan_lahan_iktl | numeric | numeric | 0.0% | 33 | 27.07 | 100.0 | 76.33; 48.9; 66.27 | Komponen IKLH: tutupan lahan (0-100) | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 5 | Indeks Kualitas Lahan (IKL) | indeks_kualitas_lahan_ikl | numeric | numeric | 0.0% | 33 | 27.07 | 100.0 | 76.24; 48.69; 64.01 | Komponen IKLH: kualitas lahan (0-100) | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 6 | Indeks Kualitas Ekosistem Gambut (IKEG) | indeks_kualitas_ekosistem_gambut_ikeg | numeric | numeric | 0.0% | 20 | 42.35 | 96.87 | 71.15; 42.35; 46.64 | Komponen IKLH: ekosistem gambut (0-100); '-' = provinsi tanpa gambut | 19 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 7 | Indeks Kualitas Air Laut (IKAL) | indeks_kualitas_air_laut_ikal | numeric | numeric | 0.0% | 34 | 63.3 | 89.48 | 89.2; 85.19; 88.32 | Komponen IKLH: air laut (0-100); '-' = tidak ada pengukuran | 4 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 8 | tahun | tahun | integer | integer | 0.0% | 1 | 2022 | 2022 | 2022 (38) | Tahun (diturunkan dari baris header) | kolom KONSTAN (selalu '2022'); tahun |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,provinsi,Indeks Kualitas Udara,Indeks Kualitas Air,Indeks Kualitas Tutupan Lahan (IKTL),Indeks Kualitas Lahan (IKL),Indeks Kualitas Ekosistem Gambut (IKEG),Indeks Kualitas Air Laut (IKAL),tahun
1,ACEH,90.62,60.41,76.33,76.24,71.15,89.2,2022
2,SUMATERA UTARA,89.69,61.2,48.9,48.69,42.35,85.19,2022
3,SUMATERA BARAT,90.65,55.64,66.27,64.01,46.64,88.32,2022
4,RIAU,90.69,53.88,51.4,50,66.54,83.95,2022
10,KEP. RIAU,90.27,56.79,59.15,58.29,63.58,85.56,2022
22,KALIMANTAN SELATAN,89.52,54.63,50.82,50.52,49.63,84.42,2022
```

### SRC-10 / Komponen Penyusun Indeks Kualitas Lingkungan Hidup Menurut Provinsi, 2023.csv
- Format: csv (reader: bps) | 2,120 byte
- SHA-256: `06ca43745149cedea0ade1f5e2b2f2605ba07cc2433960436d26229bec73f47d`
- Baris: 38 | kolom: 8 | baris duplikat penuh: 0
- Uji kunci (provinsi, tahun): UNIK (0 duplikat, 0 baris ber-null)
- Catatan: Kolom tahun diturunkan dari baris header 4.
- Catatan: 1 baris total nasional (INDONESIA) dilewati; bukan data wilayah.
- Catatan: Header memakai baris 3, 4; data baris 5-43.
- Sebaran per tahun, kolom `tahun` (2023 s.d. 2023): 2023:38

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| indeks 0-100: `0 <= Indeks Kualitas Udara <= 100` | Indeks Kualitas Udara | 38 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Air <= 100` | Indeks Kualitas Air | 38 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Tutupan Lahan (IKTL) <= 100` | Indeks Kualitas Tutupan Lahan (IKTL) | 38 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Lahan (IKL) <= 100` | Indeks Kualitas Lahan (IKL) | 38 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Ekosistem Gambut (IKEG) <= 1…` | Indeks Kualitas Ekosistem Gambut (IKEG) | 23 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Air Laut (IKAL) <= 100` | Indeks Kualitas Air Laut (IKAL) | 36 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | provinsi | provinsi | text | text | 0.0% | 38 |  |  | ACEH (1); SUMATERA UTARA (1); SUMATERA BARAT (1); RIAU (1); JAMBI (1)… | Nama provinsi (HURUF BESAR; 38 provinsi) | panjang 4-20; KANDIDAT KUNCI |
| 2 | Indeks Kualitas Udara | indeks_kualitas_udara | numeric | numeric | 0.0% | 37 | 66.67 | 97.68 | 90.94; 90.9; 90.53 | Komponen IKLH: indeks kualitas udara (0-100) | maks 2 digit desimal |
| 3 | Indeks Kualitas Air | indeks_kualitas_air | numeric | numeric | 0.0% | 38 | 40.28 | 64.67 | 61.3; 60.27; 57.05 | Komponen IKLH: indeks kualitas air sungai/permukaan (0-100); bukan ukuran ketersediaan air | maks 2 digit desimal |
| 4 | Indeks Kualitas Tutupan Lahan (IKTL) | indeks_kualitas_tutupan_lahan_iktl | numeric | numeric | 0.0% | 34 | 27.17 | 100.0 | 76.52; 49.78; 66.95 | Komponen IKLH: tutupan lahan (0-100) | maks 2 digit desimal |
| 5 | Indeks Kualitas Lahan (IKL) | indeks_kualitas_lahan_ikl | numeric | numeric | 0.0% | 36 | 27.17 | 100.0 | 76.51; 49.77; 68.98 | Komponen IKLH: kualitas lahan (0-100) | maks 2 digit desimal |
| 6 | Indeks Kualitas Ekosistem Gambut (IKEG) | indeks_kualitas_ekosistem_gambut_ikeg | numeric | numeric | 0.0% | 24 | 41.43 | 97.49 | 69.53; 42.38; 44.09 | Komponen IKLH: ekosistem gambut (0-100); '-' = provinsi tanpa gambut | 15 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 7 | Indeks Kualitas Air Laut (IKAL) | indeks_kualitas_air_laut_ikal | numeric | numeric | 0.0% | 37 | 68.56 | 86.83 | 86.75; 68.56; 86.19 | Komponen IKLH: air laut (0-100); '-' = tidak ada pengukuran | 2 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 8 | tahun | tahun | integer | integer | 0.0% | 1 | 2023 | 2023 | 2023 (38) | Tahun (diturunkan dari baris header) | kolom KONSTAN (selalu '2023'); tahun |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,provinsi,Indeks Kualitas Udara,Indeks Kualitas Air,Indeks Kualitas Tutupan Lahan (IKTL),Indeks Kualitas Lahan (IKL),Indeks Kualitas Ekosistem Gambut (IKEG),Indeks Kualitas Air Laut (IKAL),tahun
1,ACEH,90.94,61.3,76.52,76.51,69.53,86.75,2023
2,SUMATERA UTARA,90.9,60.27,49.78,49.77,42.38,68.56,2023
3,SUMATERA BARAT,90.53,57.05,66.95,68.98,44.09,86.19,2023
4,RIAU,90.89,50.84,51.27,51.59,66.19,74.39,2023
10,KEP. RIAU,90.13,54.93,66.02,66.97,63.7,81.81,2023
22,KALIMANTAN SELATAN,92.85,55.64,52.05,52.08,49.19,79.94,2023
```

### SRC-10 / Komponen Penyusun Indeks Kualitas Lingkungan Hidup Menurut Provinsi, 2024.csv
- Format: csv (reader: bps) | 2,108 byte
- SHA-256: `820554f61013936b432f91caebed34b9ae574ba3c74c8d3cb54a75a6002649df`
- Baris: 38 | kolom: 8 | baris duplikat penuh: 0
- Uji kunci (provinsi, tahun): UNIK (0 duplikat, 0 baris ber-null)
- Catatan: Kolom tahun diturunkan dari baris header 4.
- Catatan: 1 baris total nasional (INDONESIA) dilewati; bukan data wilayah.
- Catatan: Header memakai baris 3, 4; data baris 5-43.
- Sebaran per tahun, kolom `tahun` (2024 s.d. 2024): 2024:38

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| indeks 0-100: `0 <= Indeks Kualitas Udara <= 100` | Indeks Kualitas Udara | 38 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Air <= 100` | Indeks Kualitas Air | 38 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Tutupan Lahan (IKTL) <= 100` | Indeks Kualitas Tutupan Lahan (IKTL) | 38 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Lahan (IKL) <= 100` | Indeks Kualitas Lahan (IKL) | 38 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Ekosistem Gambut (IKEG) <= 1…` | Indeks Kualitas Ekosistem Gambut (IKEG) | 23 | 0 | 0.00% |  |
| indeks 0-100: `0 <= Indeks Kualitas Air Laut (IKAL) <= 100` | Indeks Kualitas Air Laut (IKAL) | 37 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | provinsi | provinsi | text | text | 0.0% | 38 |  |  | ACEH (1); SUMATERA UTARA (1); SUMATERA BARAT (1); RIAU (1); JAMBI (1)… | Nama provinsi (HURUF BESAR; 38 provinsi) | panjang 4-20; KANDIDAT KUNCI |
| 2 | Indeks Kualitas Udara | indeks_kualitas_udara | numeric | numeric | 0.0% | 37 | 69.84 | 96.41 | 92.81; 92.26; 92.27 | Komponen IKLH: indeks kualitas udara (0-100) | maks 2 digit desimal |
| 3 | Indeks Kualitas Air | indeks_kualitas_air | numeric | numeric | 0.0% | 37 | 41.22 | 65.32 | 63.25; 61.09; 53.16 | Komponen IKLH: indeks kualitas air sungai/permukaan (0-100); bukan ukuran ketersediaan air | maks 2 digit desimal |
| 4 | Indeks Kualitas Tutupan Lahan (IKTL) | indeks_kualitas_tutupan_lahan_iktl | numeric | numeric | 0.0% | 34 | 27.49 | 100.0 | 76.65; 50.26; 66.5 | Komponen IKLH: tutupan lahan (0-100) | maks 2 digit desimal |
| 5 | Indeks Kualitas Lahan (IKL) | indeks_kualitas_lahan_ikl | numeric | numeric | 0.0% | 34 | 27.49 | 100.0 | 76.66; 50.26; 66.63 | Komponen IKLH: kualitas lahan (0-100) | maks 2 digit desimal |
| 6 | Indeks Kualitas Ekosistem Gambut (IKEG) | indeks_kualitas_ekosistem_gambut_ikeg | numeric | numeric | 0.0% | 24 | 42.41 | 97.96 | 71.37; 42.41; 45.81 | Komponen IKLH: ekosistem gambut (0-100); '-' = provinsi tanpa gambut | 15 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 7 | Indeks Kualitas Air Laut (IKAL) | indeks_kualitas_air_laut_ikal | numeric | numeric | 0.0% | 38 | 70.82 | 88.34 | 83.24; 70.82; 84.18 | Komponen IKLH: air laut (0-100); '-' = tidak ada pengukuran | 1 nilai berupa token kosong ('-') - jadikan NULL di staging; maks 2 digit desimal |
| 8 | tahun | tahun | integer | integer | 0.0% | 1 | 2024 | 2024 | 2024 (38) | Tahun (diturunkan dari baris header) | kolom KONSTAN (selalu '2024'); tahun |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,provinsi,Indeks Kualitas Udara,Indeks Kualitas Air,Indeks Kualitas Tutupan Lahan (IKTL),Indeks Kualitas Lahan (IKL),Indeks Kualitas Ekosistem Gambut (IKEG),Indeks Kualitas Air Laut (IKAL),tahun
1,ACEH,92.81,63.25,76.65,76.66,71.37,83.24,2024
2,SUMATERA UTARA,92.26,61.09,50.26,50.26,42.41,70.82,2024
3,SUMATERA BARAT,92.27,53.16,66.5,66.63,45.81,84.18,2024
4,RIAU,89.66,52.69,51.29,51.25,66.65,77.47,2024
10,KEP. RIAU,92.12,53.98,66.18,66.18,63.77,85.53,2024
22,KALIMANTAN SELATAN,96.41,56.08,52.2,52,44.54,84.27,2024
```

## SRC-11 - COD-AB Indonesia (OCHA/BPS via HDX)
- Sumber: https://data.humdata.org/dataset/cod-ab-idn
- Lisensi: CC BY-IGO (atribusi OCHA/BPS)
- Grain: poligon batas wilayah ADM0..ADM4 + garis + titik
- Status kesiapan: **CHECK**
  - [relasi P9] Nama ADM2 (SRC-11) -> SRC-04: nama cocok pada 97.3% baris; 11 nama perlu alias/crosswalk.
  - [relasi P4] Kode BPS (SRC-04) <-> pcode ADM2 tanpa awalan ID (SRC-11): cakupan baris 94.9% (hanya-kiri 26, hanya-kanan 34).
- Pemeriksaan kolom yang diharapkan: kode ADM2: ADA; nama ADM2: ADA; kode ADM1: ADA

### SRC-11 / idn_admin2.geojson
- Format: geojson (reader: geojson) | 149,707,552 byte
- SHA-256: `15c1c0b449c5be5bd639c3fd39febf188842d026ddf448f7194799835d6f59ca`
- Baris: 522 | kolom: 28 | baris duplikat penuh: 0
- Uji kunci (adm2_pcode): UNIK (0 duplikat, 0 baris ber-null)
- Geometri: fitur 522; jenis (sampel) {'Polygon': 274, 'MultiPolygon': 248}; bbox [xmin,ymin,xmax,ymax] = [95.0108, -11.0076, 141.0194, 6.0769]; CRS: urn:ogc:def:crs:OGC:1.3:CRS84
- Koordinat (center_lat, center_lon): 522 valid; 0 di luar bounding box Indonesia kasar; 0 kemungkinan tertukar
- Catatan: GeoJSON dibaca streaming: hanya atribut yang diprofil; geometri hanya dilaporkan jenis dan bounding box (dari 522 fitur pertama).
- Sebaran per tahun, kolom `valid_on` (2020-04-01 s.d. 2020-04-01): 2020:522

Aturan domain (USULAN; konfirmasi pemilik data) dan hasil pengukuran pada data:

| Aturan | Kolom | Valid | Pelanggaran | % | Contoh pelanggaran |
|---|---|---|---|---|---|
| luas > 0: `0.0001 <= area_sqkm <= +inf` | area_sqkm | 522 | 0 | 0.00% |  |

| # | Kolom sumber | Nama db | Tipe terdeteksi | Tipe PG (usulan) | Null % | Distinct | Min | Max | Contoh / teratas | Definisi | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | adm2_name | adm2_name | text | text | 0.0% | 519 |  |  | Aceh Barat; Aceh Barat Daya; Aceh Besar | Nama kab/kota (awalan Kota; 4 poligon bernama Danau, waduk, hutan) | panjang 4-26 |
| 2 | adm2_name1 | adm2_name1 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 3 | adm2_name2 | adm2_name2 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 4 | adm2_name3 | adm2_name3 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 5 | adm2_pcode | adm2_pcode | text | text | 0.0% | 522 |  |  | ID1107; ID1112; ID1108 | Kode kab/kota OCHA: 'ID' + kode BPS 4 digit (mis. ID1107) | panjang 6-6; KANDIDAT KUNCI |
| 6 | adm1_name | adm1_name | text | text | 0.0% | 34 |  |  | Jawa Timur (38); Jawa Tengah (37); Sumatera Utara (34); Papua (29); J… |  | panjang 4-26 |
| 7 | adm1_name1 | adm1_name1 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 8 | adm1_name2 | adm1_name2 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 9 | adm1_name3 | adm1_name3 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 10 | adm1_pcode | adm1_pcode | text | text | 0.0% | 34 |  |  | ID35 (38); ID33 (37); ID12 (34); ID94 (29); ID32 (28); ID73 (24); ID1… | Kode provinsi OCHA (ID + kode BPS 2 digit) | panjang 4-4 |
| 11 | adm0_name | adm0_name | text | text | 0.0% | 1 |  |  | Indonesia (522) |  | kolom KONSTAN (selalu 'Indonesia'); panjang 9-9 |
| 12 | adm0_name1 | adm0_name1 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 13 | adm0_name2 | adm0_name2 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 14 | adm0_name3 | adm0_name3 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 15 | adm0_pcode | adm0_pcode | text | text | 0.0% | 1 |  |  | ID (522) |  | kolom KONSTAN (selalu 'ID'); panjang 2-2 |
| 16 | valid_on | valid_on | date | date | 0.0% | 1 | 2020-04-01 | 2020-04-01 | 2020-04-01 | Tanggal berlaku batas wilayah | kolom KONSTAN (selalu '2020-04-01') |
| 17 | valid_to | valid_to | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 18 | area_sqkm | area_sqkm | numeric | numeric | 0.0% | 522 | 10.78310453 | 44014.03200064 | 2810.08034723; 1893.15343909; 2897.32665547 | Luas poligon (km2) | maks 8 digit desimal |
| 19 | version | version | text | text | 0.0% | 1 |  |  | v01 (522) |  | kolom KONSTAN (selalu 'v01'); panjang 3-3 |
| 20 | lang | lang | text | text | 0.0% | 1 |  |  | en (522) |  | kolom KONSTAN (selalu 'en'); panjang 2-2 |
| 21 | lang1 | lang1 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 22 | lang2 | lang2 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 23 | lang3 | lang3 | empty | text | 100.0% | 0 |  |  |  |  | Kolom kosong seluruhnya. |
| 24 | adm2_ref_name | adm2_ref_name | text | text | 0.0% | 519 |  |  | Aceh Barat; Aceh Barat Daya; Aceh Besar |  | panjang 4-26 |
| 25 | center_lat | center_lat | numeric | numeric(10,7) | 0.0% | 522 | -10.686985 | 5.83949875 | 4.4522484; 3.83582325; 5.3545992 |  | lintang |
| 26 | center_lon | center_lon | numeric | numeric(10,7) | 0.0% | 522 | 95.33093506 | 140.81141547 | 96.20150419; 96.84792396; 95.49617027 |  | bujur |
| 27 | geom_geojson | geom_geojson | geometry_geojson | text | 0.0% | 522 |  |  | {"type":"Polygon","coordinates":[[[96.26835780000016,4.76799810000017… |  |  |
| 28 | _geometry_type | geometry_type | text | text | 0.0% | 2 |  |  | Polygon (274); MultiPolygon (248) |  | panjang 7-12 |

Contoh baris (4 pertama, 2 dengan null terbanyak, 3 acak):

```csv
row,adm2_name,adm2_name1,adm2_name2,adm2_name3,adm2_pcode,adm1_name,adm1_name1,adm1_name2,adm1_name3,adm1_pcode,adm0_name,adm0_name1,adm0_name2,adm0_name3,adm0_pcode,valid_on,valid_to,area_sqkm,version,lang,lang1,lang2,lang3,adm2_ref_name,center_lat,center_lon,geom_geojson,_geometry_type
1,Aceh Barat,,,,ID1107,Aceh,,,,ID11,Indonesia,,,,ID,2020-04-01,,2810.08034723,v01,en,,,,Aceh Barat,4.4522484,96.20150419,"{""type"":""Polygon"",""coordinates"":[[[96.26835780000016,4.76799810000017]",Polygon
2,Aceh Barat Daya,,,,ID1112,Aceh,,,,ID11,Indonesia,,,,ID,2020-04-01,,1893.15343909,v01,en,,,,Aceh Barat Daya,3.83582325,96.84792396,"{""type"":""MultiPolygon"",""coordinates"":[[[[96.72543270000006,4.096648900",MultiPolygon
3,Aceh Besar,,,,ID1108,Aceh,,,,ID11,Indonesia,,,,ID,2020-04-01,,2897.32665547,v01,en,,,,Aceh Besar,5.3545992,95.49617027,"{""type"":""MultiPolygon"",""coordinates"":[[[[95.43560110000016,5.656503199",MultiPolygon
4,Aceh Jaya,,,,ID1116,Aceh,,,,ID11,Indonesia,,,,ID,2020-04-01,,3878.16324023,v01,en,,,,Aceh Jaya,4.81059705,95.69887344,"{""type"":""MultiPolygon"",""coordinates"":[[[[95.36971380000006,5.253667800",MultiPolygon
521,Yahukimo,,,,ID9416,Papua,,,,ID94,Indonesia,,,,ID,2020-04-01,,14614.75145649,v01,en,,,,Yahukimo,-4.38563325,139.40729215,"{""type"":""Polygon"",""coordinates"":[[[139.96223330000032,-3.609797],[139.",Polygon
518,Way Kanan,,,,ID1807,Lampung,,,,ID18,Indonesia,,,,ID,2020-04-01,,3650.97164878,v01,en,,,,Way Kanan,-4.57303435,104.51563599,"{""type"":""Polygon"",""coordinates"":[[[104.92792880000007,-4.1923440999999",Polygon
355,Muara Enim,,,,ID1603,Sumatera Selatan,,,,ID16,Indonesia,,,,ID,2020-04-01,,6751.48193861,v01,en,,,,Muara Enim,-3.84692495,103.95226769,"{""type"":""MultiPolygon"",""coordinates"":[[[[103.80847470000009,-3.3198884",MultiPolygon
```
