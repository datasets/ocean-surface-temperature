"""Build data/*.csv from Climate Reanalyzer's daily world sea surface temperature JSON in archive/.

The JSON has one 366-slot array per year (slot i is day i+1 of the year; slot 366 is empty in non-leap years), a
'Preliminary' array for the latest two weeks that NOAA has not yet finalised, and 1982-2010 and 1991-2020 daily means.
Final values win; preliminary values fill only the days the current year has no final value for.

    python3 scripts/build.py
"""
import csv, datetime as dt, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    series = json.loads((ROOT / "archive" / "oisst2.1_world2_sst_day.json").read_text())
    by_name = {s["name"]: s["data"] for s in series}
    clim = by_name["1991-2020"]
    prelim = by_name["Preliminary"]
    years = sorted(int(n) for n in by_name if n.isdigit())
    assert years[0] == 1981 and len(clim) == 366, (years[:1], len(clim))
    daily = []
    for y in years:
        for i, v in enumerate(by_name[str(y)]):
            p = False
            if v is None and y == years[-1] and prelim[i] is not None:
                v, p = prelim[i], True
            if v is None:
                continue
            date = dt.date(y, 1, 1) + dt.timedelta(days=i)
            assert date.year == y, (y, i)
            daily.append({"date": date.isoformat(), "year": y, "day_of_year": i + 1, "sst": f"{v:.3f}",
                          "anomaly_1991_2020": f"{v - clim[i]:.3f}", "preliminary": "true" if p else "false"})
    annual = []
    for y in years:
        vals = [float(r["sst"]) for r in daily if r["year"] == y]
        if len(vals) < 300:  # 1981 starts on 1 September
            continue
        full = len(vals) >= (366 if y % 4 == 0 else 365)
        annual.append({"year": y, "sst": f"{sum(vals) / len(vals):.3f}", "days": len(vals),
                       "complete": "true" if full else "false"})
    out = ROOT / "data"
    out.mkdir(exist_ok=True)
    for name, rows in (("ocean-surface-temperature-daily.csv", daily), ("ocean-surface-temperature-annual.csv", annual)):
        with open(out / name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(len(daily), "days to", daily[-1]["date"], "|", len(annual), "years")


if __name__ == "__main__":
    main()
