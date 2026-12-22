"""Fetch the source of the data set scripps-o2-mlo and check the numbers.

Scripps O2 Program, Scripps Institution of Oceanography at UC San Diego: monthly O2/N2 and CO2 in flasks of air from the
Mauna Loa Observatory, Hawaii, from 1991 on. Licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR           download the two files to DIR, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the two files of extract/

The programme writes the two files again when new flasks are measured, and it can then correct old months. The extract
comes from the files that name the archive of 12 May 2026. With newer files the script counts the months that changed, and
the extract stays. Date of the first download: 2026-12-22.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

BASE = "https://keelinglabsites.ucsd.edu/websitedatao2/"
FILES = {"o2": "monthly_o2_mlo.csv", "co2": "monthly_co2_mlo.csv"}
HERE = os.path.dirname(os.path.abspath(__file__))
MONTHS = os.path.join(HERE, "extract", "monthly.csv")
YEARS = os.path.join(HERE, "extract", "yearly.csv")
HEAD = "year,month,date,o2_per_meg,o2_seasonal_removed_per_meg,o2_fit_per_meg,co2_ppm,co2_seasonal_removed_ppm,co2_fit_ppm"
YEAR_HEAD = "year,o2_months,co2_months,o2_per_meg,co2_ppm"
O2_SHARE = 0.2095                                      # moles of O2 in one mole of air, from the page of the programme

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(path):
    """The rows of one source file: {(year, month): [the ten columns as text]}."""
    rows = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            cells = [c.strip() for c in line.split(",")]
            if len(cells) == 10 and cells[0].isdigit():
                rows[int(cells[0]), int(cells[1])] = cells
    return rows


def extract(folder):
    """The text of the two extracts, from the source files in the folder."""
    o2, co2 = (read(os.path.join(folder, FILES[g])) for g in ("o2", "co2"))
    if o2.keys() != co2.keys():
        fault("the two files do not have the same months")
    months, years, means = [HEAD], [YEAR_HEAD], {}
    for key in sorted(o2):
        a, b = o2[key], co2[key]
        if a[4] == b[4] == "NaN" and key[0] == 2026:   # the months to come, which only the fit has
            continue
        months.append(",".join([str(key[0]), str(key[1]), a[3], a[4], a[5], a[6], b[4], b[5], b[6]]).replace("NaN", "nan"))
        means.setdefault(key[0], []).append((a[4] != "NaN", b[4] != "NaN", float(a[8]), float(b[8])))
    for year, rows in means.items():
        if len(rows) == 12:                            # column 9 of the source: a missing month has the value of the fit
            n = len(rows)
            years.append(f"{year},{sum(r[0] for r in rows)},{sum(r[1] for r in rows)},"
                         f"{sum(r[2] for r in rows) / n:.1f},{sum(r[3] for r in rows) / n:.2f}")
    return "\n".join(months) + "\n", "\n".join(years) + "\n"


def line(xs, ys):
    """The slope of the best line and its standard error."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    rest = sum((y - my - slope * (x - mx)) ** 2 for x, y in zip(xs, ys))
    return slope, math.sqrt(rest / (n - 2) / sxx)


def check():
    with open(YEARS, encoding="utf-8") as f:
        rows = {int(r["year"]): r for r in csv.DictReader(f)}
    with open(MONTHS, encoding="utf-8") as f:
        months = list(csv.DictReader(f))
    if list(rows) != list(range(1991, 2026)):
        fault("the years are not 1991 to 2025")
    for r in months:                                   # a measured value is near the fit; two months of O2 are not
        far = abs(float(r["o2_per_meg"]) - float(r["o2_fit_per_meg"])) > 30
        if far != ((r["year"], r["month"]) in (("2018", "12"), ("2022", "2"))):
            fault(f"O2 of {r['year']}-{r['month']} is {r['o2_per_meg']}, and the fit has {r['o2_fit_per_meg']}")
        if abs(float(r["co2_ppm"]) - float(r["co2_fit_ppm"])) > 3:
            fault(f"CO2 of {r['year']}-{r['month']} is {r['co2_ppm']}, and the fit has {r['co2_fit_ppm']}")
    for y, r in rows.items():
        for gas in ("o2", "co2"):
            known = sum(m[{"o2": "o2_per_meg", "co2": "co2_ppm"}[gas]] != "nan" for m in months if m["year"] == str(y))
            if known != int(r[f"{gas}_months"]):
                fault(f"{y} has {known} months of {gas}")
    rise = float(rows[2024]["co2_ppm"]) - float(rows[2000]["co2_ppm"])
    fall = -O2_SHARE * (float(rows[2024]["o2_per_meg"]) - float(rows[2000]["o2_per_meg"]))
    if (round(rise, 1), round(fall)) != (54.7, 118):
        fault(f"from 2000 to 2024 CO2 rises by {rise:.1f} ppm and O2 falls by {fall:.0f} ppm")
    span = [r for y, r in rows.items() if 2000 <= y <= 2024]
    slope, u = line([float(r["co2_ppm"]) for r in span], [O2_SHARE * float(r["o2_per_meg"]) for r in span])
    if (round(slope, 2), round(u, 2)) != (-2.18, 0.01):
        fault(f"the slope is {slope:.3f} +- {u:.3f}")
    print(f"{len(months)} months, {len(rows)} years; 2000 to 2024: CO2 +{rise:.1f} ppm, O2 -{fall:.0f} ppm, slope {slope:.2f} +- {u:.2f}")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    newer = False
    for name in FILES.values():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                newer = True
                print(f"note: {name} is not the file of 12 May 2026")
    for path, text in zip((MONTHS, YEARS), extract(out)):
        if newer and not write:
            with open(path, encoding="utf-8") as f:
                old = f.read().splitlines()
            print(f"{os.path.basename(path)}: {len(set(old) - set(text.splitlines()))} of {len(old) - 1} rows changed")
            continue
        if write:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{os.path.basename(path)} is not the extract of the source")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
