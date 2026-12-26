#!/usr/bin/env python3
"""One day of the air at two stations of the German weather service: temperature, humidity and pressure for each hour.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the two archives into FOLDER, and compare them with extract/ as well
"""

import csv
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/moisture/recent/stundenwerte_TF_%s_akt.zip"
STATIONS = {"Potsdam": "03987", "Warnemünde": "04271"}
DAY = "20260812"
HEAD = ["station", "hour_utc", "temperature_C", "relative_humidity_percent", "vapour_pressure_hPa", "dew_point_C", "pressure_hPa"]
COLUMNS = ["TT_STD", "RF_STD", "VP_STD", "TD_STD", "P_STD"]
RATIO = 18.015 / 28.965
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "two-stations.csv"), newline="", encoding="utf-8") as f:
        lines = list(csv.reader(line for line in f if not line.startswith("#")))
    if lines[0] != HEAD:
        fault("the columns are not as asked")
    return lines[1:]


def check():
    table = rows()
    for name in STATIONS:
        mine = [r for r in table if r[0] == name]
        if [int(r[1]) for r in mine] != list(range(24)):
            fault(f"{name} does not have the hours 0 to 23")
        humidity = [float(r[3]) for r in mine]
        water = [1000 * RATIO * float(r[4]) / (float(r[6]) - float(r[4])) for r in mine]
        warm = [float(r[2]) for r in mine]
        print(f"{name}: {min(warm)} to {max(warm)} °C, {min(humidity)} to {max(humidity)} percent, "
              f"{min(water):.1f} to {max(water):.1f} g of water for each kilogram of dry air")
        for r, w in zip(mine, water):
            if not 4 < w < 10 or not 20 < float(r[3]) <= 100:
                fault(f"{name}, hour {r[1]}: a number that cannot be right")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    found = []
    for name, number in STATIONS.items():
        path = os.path.join(out, f"{number}.zip")
        if not os.path.exists(path):
            request = urllib.request.Request(BASE % number, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with zipfile.ZipFile(path) as z:
            inside = next(n for n in z.namelist() if n.startswith("produkt"))
            text = z.read(inside).decode("latin-1")
        for r in csv.DictReader(io.StringIO(text), delimiter=";"):
            if r["MESS_DATUM"].strip()[:8] == DAY:
                found.append([name, str(int(r["MESS_DATUM"].strip()[8:]))] + [r[c].strip() for c in COLUMNS])
    if not found:
        fault("the day is not in these archives any more; look in the folder historical/ beside recent/")
    elif found != rows():
        for a, b in zip(found, rows()):
            if a != b:
                fault(f"now {a}, and in extract/ {b}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
