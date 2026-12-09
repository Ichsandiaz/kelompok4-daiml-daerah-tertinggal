# Kartu Data (Data Dictionary & Aturan Anti-Leakage) — Task 2.1

Total **45 kolom** pada `master_features_v4.csv` (514 kabupaten/kota, 0 missing values).

| No | Nama Kolom | Tipe / Unit | Kelompok | Peran di Modeling (Anti-Leakage) | Deskripsi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `bps_kabkota_code` | integer | identifier | **DROP** (identitas / diagnostik *join*) | Official BPS kode wilayah for the regency, resolved through the boundary-to-BPS crosswalk. |
| 2 | `kabkota_name` | text | identifier | **DROP** (identitas / diagnostik *join*) | Regency/city name as recorded by BPS (matched_bps_name). |
| 3 | `prov_name` | text | identifier | **GROUP KEY** (`GroupKFold`, bukan fitur latih) | Province name, BPS naming, 38 distinct values. |
| 4 | `shapeName` | text | identifier | **DROP** (identitas / diagnostik *join*) | Regency name as recorded in the geoBoundaries ADM2 boundary layer (join key used before the crosswalk). |
| 5 | `crosswalk_match_type` | categorical | join-quality diagnostic | **DROP** (identitas / diagnostik *join*) | How this row's shapeName was matched to a BPS record: exact (n=503), manual_alias (n=7), or fuzzy (n=4). |
| 6 | `crosswalk_match_score` | float, 0-1 | join-quality diagnostic | **DROP** (identitas / diagnostik *join*) | String-similarity score of the match. 1.0 for exact and manual_alias rows; 0.82-1.0 for fuzzy rows. |
| 7 | `ipm_2023` | float, index 0-100 | socioeconomic | **FITUR SOSIOEKONOMI** (dipakai di Exp 1, dibuang di Exp 2) | Human Development Index (IPM), 2023, BPS Web API var_id 413 (new methodology series). |
| 8 | `ipm_2024` | float, index 0-100 | socioeconomic | **FITUR SOSIOEKONOMI** (dipakai di Exp 1, dibuang di Exp 2) | Human Development Index (IPM), 2024, BPS Web API var_id 413. |
| 9 | `ppm_2023` | float, percent | socioeconomic | **FITUR SOSIOEKONOMI** (dipakai di Exp 1, dibuang di Exp 2) | Poverty rate (persentase penduduk miskin), 2023, BPS Web API. |
| 10 | `ppm_2024` | float, percent | socioeconomic | **FITUR SOSIOEKONOMI** (dipakai di Exp 1, dibuang di Exp 2) | Poverty rate, 2024, BPS Web API. |
| 11 | `population_2023` | integer, persons | socioeconomic | **FITUR SOSIOEKONOMI** (dipakai di Exp 1, dibuang di Exp 2) | Total population, 2023, BPS. |
| 12 | `population_2024` | integer, persons | socioeconomic | **FITUR SOSIOEKONOMI** (dipakai di Exp 1, dibuang di Exp 2) | Total population, 2024, BPS. |
| 13 | `ntl_radiance_mean` | float, nW/cm2/sr | nighttime lights | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean VIIRS Black Marble (VNP46A2) gap-filled, BRDF-corrected nighttime radiance, 2023 annual composite, 500 m native resolution. |
| 14 | `ntl_no_data` | boolean | data-quality flag | **DROP** (konstan / varians = 0) | True if the zonal-statistics pull returned no valid pixels for this district (False for all 514 rows in this release). |
| 15 | `elevation_mean_m` | float, meters | terrain | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean elevation, USGS SRTM, 30 m native resolution. |
| 16 | `elevation_std_m` | float, meters | terrain | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal standard deviation of elevation, USGS SRTM. |
| 17 | `elevation_no_data` | boolean | data-quality flag | **DROP** (konstan / varians = 0) | True if the zonal-statistics pull returned no valid pixels for this district (False for all 514 rows). |
| 18 | `pct_tree_cover` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as tree cover, ESA WorldCover v200 (2021). |
| 19 | `pct_shrubland` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as shrubland, ESA WorldCover v200. |
| 20 | `pct_grassland` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as grassland, ESA WorldCover v200. |
| 21 | `pct_cropland` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as cropland, ESA WorldCover v200. |
| 22 | `pct_built_up` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as built-up, ESA WorldCover v200. |
| 23 | `pct_bare_sparse_veg` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as bare / sparse vegetation, ESA WorldCover v200. |
| 24 | `pct_snow_ice` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as snow/ice, ESA WorldCover v200 (near-zero nationally). |
| 25 | `pct_water` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as open water, ESA WorldCover v200. |
| 26 | `pct_wetland` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as herbaceous wetland, ESA WorldCover v200. |
| 27 | `pct_mangroves` | float, percent | land cover | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Percent of district area classified as mangroves, ESA WorldCover v200. |
| 28 | `pct_moss_lichen` | float, percent | land cover | **DROP** (konstan / varians = 0) | Percent of district area classified as moss and lichen, ESA WorldCover v200 (near-zero nationally). |
| 29 | `landcover_no_data` | boolean | data-quality flag | **DROP** (konstan / varians = 0) | True if the zonal-statistics pull returned no valid pixels for this district (False for all 514 rows). |
| 30 | `tertinggal_status` | categorical | target label | **TARGET** (pilih salah satu, buang pasangannya) | Official three-level designation: Tidak Tertinggal (n=484), Tertinggal (n=18), Sangat Tertinggal (n=12), from Permendes PDT No. 11/2025. |
| 31 | `is_tertinggal` | boolean | target label | **TARGET** (pilih salah satu, buang pasangannya) | Collapsed binary form of tertinggal_status. True for Tertinggal or Sangat Tertinggal (n=30 of 514). |
| 32 | `allsky_sfc_sw_dwn_mean` | float, native units of the source product | solar | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean all-sky surface shortwave downward radiation, NASA POWER syn1deg product (S3 Zarr), 2020-2024 mean. Unit as documented by the source syn1deg/CERES product; not independently re-verified against live source metadata for this release, confirm against NASA POWER documentation before use in unit-sensitive analysis. |
| 33 | `t2m_mean` | float, degrees Celsius | weather | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean 2-meter air temperature, NASA POWER MERRA-2 product, 2020-2024 mean. Range in this release (14.7-28.3) is consistent with degrees Celsius. |
| 34 | `ws10m_mean` | float, m/s | weather | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean wind speed at 10 m, NASA POWER MERRA-2 product, 2020-2024 mean. Reference field, not used as the project's primary wind feature (see wind_speed_100m_mean_ms). |
| 35 | `ws50m_mean` | float, m/s | weather | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean wind speed at 50 m, NASA POWER MERRA-2 product, 2020-2024 mean. Reference field; r=0.974 correlated with ws10m_mean. |
| 36 | `rh2m_mean` | float, percent | weather | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean relative humidity at 2 m, NASA POWER MERRA-2 product, 2020-2024 mean. |
| 37 | `prectotcorr_mean` | float, mm/day | weather | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean bias-corrected total precipitation, NASA POWER MERRA-2 product, 2020-2024 mean. |
| 38 | `solar_zonal_fallback` | boolean | data-quality flag | **DROP** (konstan / varians = 0) | True if the solar zonal statistic used the nearest-centroid fallback instead of the all-touched zonal mean (False for all 514 rows in this release). |
| 39 | `weather_zonal_fallback` | boolean | data-quality flag | **DROP** (konstan / varians = 0) | True if the weather zonal statistic used the nearest-centroid fallback instead of the all-touched zonal mean (False for all 514 rows in this release). |
| 40 | `wind_speed_100m_mean_ms` | float, m/s | wind | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Zonal mean wind speed at 100 m hub height, Global Wind Atlas 3.0, 10-year modeled mean, 250 m native resolution. Primary wind feature used in the companion study's models. |
| 41 | `wind_no_data` | boolean | data-quality flag | **DROP** (konstan / varians = 0) | True if the zonal-statistics pull returned no valid pixels for this district (False for all 514 rows). |
| 42 | `road_length_km` | float, kilometers | infrastructure | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Total road length within the district polygon, OpenStreetMap via Geofabrik regional extracts. |
| 43 | `road_density_km_per_km2` | float, km per km2 | infrastructure | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Road length divided by district area. |
| 44 | `dist_to_primary_trunk_km` | float, kilometers | infrastructure | **FITUR GEOSPASIAL/IKLIM/INFRA** (dipakai di Exp 1 & Exp 2) | Distance from the district's geometric polygon centroid to the nearest primary or trunk road. |
| 45 | `centroid_type` | categorical | infrastructure | **DROP** (konstan / varians = 0) | Method used to compute the district centroid for dist_to_primary_trunk_km. All 514 rows are geometric (population-weighted centroids were not computable, see article Section 5). |
