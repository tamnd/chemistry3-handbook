#!/usr/bin/env python3
"""Indicators of Global Climate Change 2025: warming, the part of it that people made, and the radiative forcing since 1750.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the files into DIR, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://doi.org/10.5194/essd-18-3889-2026 and its data, both CC BY 4.0. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import io
import os
import re
import sys
import urllib.request
import zipfile
from xml.etree import ElementTree

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = "https://raw.githubusercontent.com/ClimateIndicator/data/d9726573dccd9381652432b58b38f670af493c1c/data/base/"
FILES = {
    "annual_averages.csv": DATA + "global_mean_temperatures/annual_averages.csv",
    "multi_method_timeseries.csv": DATA + "anthropogenic_warming/multi_method_timeseries.csv",
    "ERF_best_aggregates.csv": DATA + "effective_radiative_forcing/ERF_best_aggregates.csv",
    "essd-18-3889-2026-t03.xlsx": "https://essd.copernicus.org/articles/18/3889/2026/essd-18-3889-2026-t03.xlsx",
}
ROWS = [("co2", "CO2"), ("ch4", "CH4"), ("n2o", "N2O"), ("halogenated", "Halogenated"), ("ozone", "Ozone"),
        ("stratospheric_water", "Stratospheric"), ("aerosol_radiation", "Aerosol-radiation"), ("aerosol_cloud", "Aerosol-cloud"),
        ("land_use", "Land use"), ("dark_particles_on_snow", "Light-absorbing"), ("contrails", "Contrails"),
        ("people", "Total anthropogenic"), ("sun", "Solar")]
VALUE = re.compile("([-\u2212]?[0-9.]+) *\\[ *([-\u2212+]?[0-9.]+) to ([-\u2212+]?[0-9.]+) *\\]")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def cells(path):
    """The rows of the first sheet, each a list of texts."""
    n = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(path) as z:
        words = ["".join(t.text or "" for t in s.iter(n + "t")) for s in ElementTree.fromstring(z.read("xl/sharedStrings.xml"))]
        out = []
        for row in ElementTree.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(n + "row"):
            line = [""] * 5
            for c in row.iter(n + "c"):
                v = c.find(n + "v")
                k = ord(c.get("r")[0]) - 65
                if v is not None and k < 5:
                    line[k] = words[int(v.text)] if c.get("t") == "s" else v.text
            out.append(line)
    return out


def source(folder, name):
    with open(os.path.join(folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def make(folder):
    """The three extracts as texts."""
    human = {r["timebound_lower"]: r["Multi-method mean"] for r in source(folder, "multi_method_timeseries.csv")}
    warm = io.StringIO()
    w = csv.writer(warm, lineterminator="\n")
    w.writerow(["year", "observed_C", "made_by_people_C"])
    for r in source(folder, "annual_averages.csv"):
        y = r["timebound_lower"]
        w.writerow([y, r["GMST"], f"{float(human[y]):.3f}" if y in human else ""])
    years = io.StringIO()
    w = csv.writer(years, lineterminator="\n")
    w.writerow(["year", "co2", "ch4", "n2o", "halogenated", "ozone", "aerosol", "people", "sun", "volcanoes"])
    for r in source(folder, "ERF_best_aggregates.csv"):
        w.writerow([r["timebound_lower"], *(f"{float(r[k]):.3f}" for k in ("CO2", "CH4", "N2O", "halogen", "O3", "aerosol", "anthro", "solar", "volcanic"))])
    table = io.StringIO()
    w = csv.writer(table, lineterminator="\n")
    w.writerow(["forcer", "mean_W_per_m2", "low_W_per_m2", "high_W_per_m2"])
    rows = cells(os.path.join(folder, "essd-18-3889-2026-t03.xlsx"))
    for name, start in ROWS:
        row = next(r for r in rows if r[0].strip().startswith(start))
        w.writerow([name, *(x.replace("\u2212", "-").lstrip("+") for x in VALUE.search(row[3]).groups())])
    return {"warming.csv": warm.getvalue(), "forcing-years.csv": years.getvalue(), "forcing-2025.csv": table.getvalue()}


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    warm = {int(r["year"]): float(r["observed_C"]) for r in read("warming.csv")}
    if sorted(warm) != list(range(1850, 2026)):
        fault("the years of the warming are not 1850 to 2025")
    start = sum(warm[y] for y in range(1850, 1901)) / 51
    late = sum(warm[y] for y in range(2016, 2026)) / 10
    print(f"warming: mean of 1850 to 1900 {start:.3f} C, of 2016 to 2025 {late:.2f} C")
    if abs(start) > 0.005 or abs(late - 1.26) > 0.01:
        fault("the means of the warming are not those of the paper")
    table = {r["forcer"]: float(r["mean_W_per_m2"]) for r in read("forcing-2025.csv")}
    total = sum(v for k, v in table.items() if k not in ("people", "sun"))
    if abs(total - table["people"]) > 0.03:
        fault(f"the parts give {total:.2f} W/m2 and the sum of the table is {table['people']}")
    last = read("forcing-years.csv")[-1]
    for a, b in (("co2", "co2"), ("ch4", "ch4"), ("n2o", "n2o"), ("ozone", "ozone"), ("people", "people")):
        if abs(float(last[a]) - table[b]) > 0.006:
            fault(f"{a}: the years end at {last[a]} and the table has {table[b]}")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") if os.path.exists(os.path.join(HERE, "SHA256SUMS")) else io.StringIO() as f:
        want = dict(reversed(line.split(None, 1)) for line in f.read().splitlines())
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if name in want and hashlib.sha256(f.read()).hexdigest() != want[name]:
                print(f"{name}: the file has changed since our download")
    for name, text in make(out).items():
        here = os.path.join(HERE, "extract", name)
        if write:
            os.makedirs(os.path.dirname(here), exist_ok=True)
            with open(here, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        with open(here, encoding="utf-8", newline="") as f:
            if f.read() != text:
                fault(f"{name}: the extract is not the table of the source")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or len(args) > 2 or (len(args) == 2 and args[0] != "--write"):
        sys.exit(__doc__)
    if args[0] != "--check":
        fetch(args[-1], args[0] == "--write")
    check()
    sys.exit(1 if faults else 0)
