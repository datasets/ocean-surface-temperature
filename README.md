The world's ocean surface reached 21.18°C on 26 August 2026, the warmest day in NOAA's satellite-based OISST record, which starts in 1981, by 0.01°C over April 2024. 2026 will be the warmest year in the record: up to mid-December its ocean surface averaged 21.03°C, about 0.08°C above 2024 over the same days, too wide a gap for the last two weeks to close. This dataset has the daily average sea surface temperature of the world ocean between 60°S and 60°N since September 1981, the difference from the 1991-2020 average for each day, and yearly means. It comes from NOAA's OISST v2.1 as averaged by Climate Reanalyzer at the University of Maine.

## What stands out

- **2026 holds the record for most of its days.** Of its 328 days with final values, 189 were the warmest for that day of the year, against 140 for 2024 and 37 for 2023, the only other years to hold any.
- **About half a degree warmer than the 1990s.** Yearly means rose from 20.16°C in the 1990s to 20.71°C in 2016-2025. The four warmest complete years are 2024 (20.94°C), 2023, 2025 and 2020.
- **The widest gap yet.** On 6 November 2026 the ocean surface was 0.89°C above the 1991-2020 average for the time of year, the largest gap in the record; preliminary values for mid-December run higher still.

## Data

- `data/ocean-surface-temperature-daily.csv`: one row per day from 1 September 1981: temperature in °C, the difference from the 1991-2020 average for that day, and whether the value is still preliminary.
- `data/ocean-surface-temperature-annual.csv`: one row per year from 1982: mean of the daily values, the number of days, and whether the year is complete (2026 is year to date).

## Caveats

- **It is the ocean between 60°S and 60°N,** not the polar seas, averaged over the area by Climate Reanalyzer from NOAA's gridded OISST data; other datasets (ERA5, HadSST) give somewhat different absolute values.
- **The latest weeks are preliminary** (from 22 November 2026 at retrieval) and tend to run slightly warm; NOAA's final values replace them, and the weekly refresh picks those up.

## Source and licence

Climate Reanalyzer (n.d.), [Daily Sea Surface Temperature](https://climatereanalyzer.org/clim/sst_daily/), Climate Change Institute, University of Maine, retrieved 19 December 2026 and archived in `archive/`; underlying data from NOAA NCEI's [OISST v2.1](https://www.ncei.noaa.gov/products/optimum-interpolation-sst).

Climate Reanalyzer content is licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/); NOAA OISST is US Government public domain. Credit Climate Reanalyzer (University of Maine) and NOAA OISST.

Changes made here: one row per day with a date instead of one array per year, the preliminary values merged in for the latest days, the difference from the 1991-2020 average computed for each day, and yearly means added.

## Upkeep

Living: updated weekly. A GitHub Actions workflow re-downloads Climate Reanalyzer's series every Monday, rebuilds `data/`, checks it with the DataPressr data gate and commits any change.
