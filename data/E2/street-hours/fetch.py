#!/usr/bin/env python3
"""Each hour of the year 2024 at three public stations: nitrogen monoxide, nitrogen dioxide, ozone and fine particles in
Salt Lake City (Hawthorne), Los Angeles (North Main Street) and Riverside (Rubidoux), from AirData of the U.S. Environmental
Protection Agency.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the four files into DIR (about 250 MB), compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://aqs.epa.gov/aqsweb/airdata/download_files.html, work of the government of the United States. Date of the first
download: 2026-12-24. The files are made again twice a year, so their checksums may change when a state mends a number.
"""

import csv
import io
import os
import sys
import urllib.request
import zipfile

BASE = "https://aqs.epa.gov/aqsweb/airdata/"
FILES = ("hourly_NONOxNOy_2024.zip", "hourly_42602_2024.zip", "hourly_44201_2024.zip", "hourly_88101_2024.zip")
COLUMNS = ("NO_ppb", "NO2_ppb", "O3_ppb", "PM25_ug_m3")
NAMES = {"Nitric oxide (NO)": "NO_ppb", "Nitrogen dioxide (NO2)": "NO2_ppb", "Ozone": "O3_ppb", "PM2.5 - Local Conditions": "PM25_ug_m3"}
# station: state, county and site number, then the number of the instrument (POC) for each column
STATIONS = {
    "salt-lake-city": (("49", "035", "3006"), {"NO_ppb": "2", "NO2_ppb": "3", "O3_ppb": "1", "PM25_ug_m3": "4"}),
    "los-angeles": (("06", "037", "1103"), {"NO_ppb": "9", "NO2_ppb": "3", "O3_ppb": "1", "PM25_ug_m3": "3"}),
    "riverside": (("06", "065", "8001"), {"NO_ppb": "9", "NO2_ppb": "3", "O3_ppb": "1", "PM25_ug_m3": "3"}),
}
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def lines(path):
    with zipfile.ZipFile(path) as z, z.open(next(n for n in z.namelist() if n.endswith(".csv"))) as f:
        yield from csv.reader(io.TextIOWrapper(f, "utf-8", "replace"))


def tables(folder):
    """A table for each station: one row for each hour, local standard time, with the four numbers or nan."""
    site = {s[0]: name for name, s in STATIONS.items()}
    hours = {name: {} for name in STATIONS}
    for file in FILES:
        rows = lines(os.path.join(folder, file))
        at = {name: i for i, name in enumerate(next(rows))}
        for r in rows:
            name, column = site.get((r[0], r[1], r[2])), NAMES.get(r[at["Parameter Name"]])
            if name and column and STATIONS[name][1][column] == r[at["POC"]]:
                value = float(r[at["Sample Measurement"]]) * (1000 if r[at["Units of Measure"]] == "Parts per million" else 1)
                hours[name].setdefault(r[at["Date Local"]] + "T" + r[at["Time Local"]][:2], {})[column] = f"{value:.1f}"
    out = {}
    for name, got in hours.items():
        text = io.StringIO()
        w = csv.writer(text, lineterminator="\n")
        w.writerow(["hour", *COLUMNS])
        for hour in sorted(got):
            w.writerow([hour, *(got[hour].get(c, "nan") for c in COLUMNS)])
        out[name] = text.getvalue()
    return out


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mean(rows, column, months, hours=range(24)):
    v = [float(r[column]) for r in rows if int(r["hour"][5:7]) in months and int(r["hour"][11:]) in hours and r[column] != "nan"]
    return sum(v) / len(v)


def check():
    """Each table has nearly all hours of the year, and the two smogs are in it."""
    for name in STATIONS:
        rows = read(name)
        for column in COLUMNS:
            n = sum(r[column] != "nan" for r in rows)
            print(f"{name}: {n} of 8784 hours with {column}")
            if n < 7900:
                fault(f"{name}: too few hours with {column}")
        noon, night = mean(rows, "O3_ppb", (7,), (12, 13, 14)), mean(rows, "O3_ppb", (7,), (4, 5, 6))
        winter, summer = mean(rows, "NO_ppb", (12,)), mean(rows, "NO_ppb", (7,))
        print(f"{name}: ozone in July {noon:.1f} ppb after noon and {night:.1f} ppb before sunrise; NO {winter:.1f} ppb in December, {summer:.1f} in July")
        if noon < 1.5 * night or winter < 4 * summer:
            fault(name + ": the two seasons do not look as they should")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    for file in FILES:
        path = os.path.join(folder, file)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + file, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                while part := r.read(1 << 20):
                    f.write(part)
    for name, text in tables(folder).items():
        kept = os.path.join(HERE, "extract", name + ".csv")
        if write:
            with open(kept, "w", encoding="utf-8") as f:
                f.write(text)
        with open(kept, encoding="utf-8") as f:
            if f.read() != text:
                fault(name + ": the extract does not come from these files")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
