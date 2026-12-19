# Fact check: ocean-surface-temperature

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks against `archive/oisst2.1_world2_sst_day.json` (arrays per year, 'Preliminary', '1991-2020'): max 21.183 on 2026-08-26 (slot 238); 2024 max 21.173 on 2024-04-24; 2026 data to 2026-12-17 with 23 preliminary days; 2026 mean to 17 Dec 21.032 vs 2024 same 351 slots 20.952 (+0.08); record-for-day-of-year (by slot, final values only) 2026 189 of 328, 2024 140, 2023 37 (with preliminary: 212, 140, 14); annual means 1990s 20.155, 2016-2025 20.710; warmest complete years 2024 20.940, 2023 20.889, 2025 20.818, 2020 20.678; largest anomaly on final data 0.890 on 2026-11-06 (whole record); preliminary max 0.941 on 2026-12-14; preliminary days 2026-11-22 to 2026-12-17 (final 26-28 Nov in between). 16,544 daily rows.

Claims not in the data: the licence (Climate Reanalyzer footer: CC BY 4.0), the 60°S-60°N cosine-weighted method (Climate Reanalyzer SST page), "other datasets give different absolute values".
