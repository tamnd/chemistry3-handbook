"""Fetch the two sources of the data set hot-carbon and check the numbers.

Hawaii Ocean Time-series, Station ALOHA, 22 deg 45 min N, 158 deg W: the carbon of the surface water on each cruise since
1988 (Zenodo, 10.5281/zenodo.15060931), and the bottles of one cruise from the surface down to 4500 dbar (BCO-DMO,
10.26008/1912/bco-dmo.3773.3). Both have the licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR           download the two files to DIR, compare them with the extracts, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the two files of extract/

Date of the download: 2026-12-22.
"""

import csv
import datetime
import hashlib
import math
import os
import sys
import urllib.parse
import urllib.request

SURFACE = "HOT_surface_CO2.txt"
BOTTLES = "bottles-348.csv"
COLUMNS = "HOT_ID,time,STNNBR,CASTNO,ROSETTE_POS,CTDPRS,CTDTMP,CTDSAL,DIC,ALKALIN"
URLS = {
    SURFACE: "https://zenodo.org/api/records/15060931/files/HOT_surface_CO2.txt/content",
    BOTTLES: "https://erddap.bco-dmo.org/erddap/tabledap/bcodmo_dataset_3773_v3.csv?"
             + urllib.parse.quote(COLUMNS + '&HOT_ID="HOT-348"&STNNBR=2', safe="&="),
}
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {"surface": os.path.join(HERE, "extract", "surface.csv"), "profile": os.path.join(HERE, "extract", "profile.csv")}
TAKE = [("temperature_c", "temp"), ("salinity", "sal"), ("total_carbon", "DIC"), ("alkalinity", "TA"),
        ("ph", "pHcalc_insitu"), ("ph_measured", "pHmeas_insitu"), ("pco2_uatm", "pCO2calc_insitu"),
        ("free_co2", "freeCO2_insitu"), ("carbonate", "carbonate_insitu"), ("omega_aragonite", "aragsatcalc_insitu")]
FIRST = datetime.date(1988, 10, 1)

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def surface(path):
    """The table of the surface: a row for each cruise that has both total carbon and alkalinity."""
    with open(path, encoding="latin-1", newline="") as f:
        lines = [ln.rstrip("\r\n").split("\t") for ln in f]
    head = next(i for i, c in enumerate(lines) if c[0] == "cruise")
    out = ["cruise,date,year," + ",".join(a for a, _ in TAKE)]
    for cells in lines[head + 1:]:
        if not cells[0].strip().isdigit():
            continue
        row = dict(zip(lines[head], (c.strip() for c in cells)))
        if float(row["pHcalc_insitu"]) < 0:            # -999 means that a value is missing
            continue
        day = FIRST + datetime.timedelta(int(row["days"]))
        if day.strftime("%d-%b-%y").lstrip("0") != row["date"].lstrip("0"):
            fault(f"cruise {row['cruise']}: {row['days']} days is {day}, and the file has {row['date']}")
        year = day.year + (day - datetime.date(day.year, 1, 1)).days / 365.25
        values = ["nan" if float(row[b]) == -999 else row[b] for _, b in TAKE]
        out.append(",".join([row["cruise"], day.isoformat(), f"{year:.3f}"] + values))
    return "\n".join(out) + "\n"


def profile(path):
    """The bottles of cruise 348 that have both total carbon and alkalinity, from the surface down."""
    with open(path, encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["HOT_ID"] == "HOT-348" and "NaN" not in (r["DIC"], r["ALKALIN"])]
    rows.sort(key=lambda r: float(r["CTDPRS"]))
    out = ["date,pressure_dbar,temperature_c,salinity,total_carbon,alkalinity"]
    out += [",".join([r["time"][:10], r["CTDPRS"], r["CTDTMP"], r["CTDSAL"], r["DIC"], r["ALKALIN"]]) for r in rows]
    return "\n".join(out) + "\n"


def line(xs, ys):
    """The slope of the best line and its standard error."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    rest = sum((y - my - slope * (x - mx)) ** 2 for x, y in zip(xs, ys))
    return slope, math.sqrt(rest / (n - 2) / sxx)


def check():
    with open(OUT["surface"], encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(OUT["profile"], encoding="utf-8") as f:
        bottles = list(csv.DictReader(f))
    if (len(rows), rows[0]["date"], rows[-1]["date"]) != (339, "1988-10-31", "2023-12-28"):
        fault(f"{len(rows)} cruises from {rows[0]['date']} to {rows[-1]['date']}")
    years = [float(r["year"]) for r in rows]
    want = {"ph": (-0.0019, 0.0001, 4), "pco2_uatm": (1.98, 0.07, 2), "omega_aragonite": (-0.0090, 0.0005, 4),
            "carbonate": (-0.59, 0.03, 2), "total_carbon": (1.11, 0.08, 2)}
    for name, (slope, error, digits) in want.items():
        got = line(years, [float(r[name]) for r in rows])
        if (round(got[0], digits), round(got[1], digits)) != (slope, error):
            fault(f"the slope of {name} is {got[0]:.5f} +- {got[1]:.5f}")
    for name, first, last, near in (("ph", 8.110, 8.037, 0.0005), ("carbonate", 239.4, 215.4, 0.06), ("total_carbon", 1956.2, 2002.2, 0.06),
                                    ("omega_aragonite", 3.80, 3.43, 0.006), ("pco2_uatm", 329.7, 406.5, 0.06)):
        got = [sum(float(r[name]) for r in part) / 10 for part in (rows[:10], rows[-10:])]
        if max(abs(got[0] - first), abs(got[1] - last)) > near:
            fault(f"{name}: the means of the first and the last ten cruises are {got}")
    if (len(bottles), bottles[0]["pressure_dbar"], bottles[-1]["pressure_dbar"]) != (15, "5.9", "4498.3"):
        fault("the profile does not have its 15 bottles")
    print(f"{len(rows)} cruises, {rows[0]['date']} to {rows[-1]['date']}; {len(bottles)} bottles of cruise 348")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in URLS.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                print(f"note: {name} is not the file of 2026-12-22")
    for name, text in (("surface", surface(os.path.join(folder, SURFACE))), ("profile", profile(os.path.join(folder, BOTTLES)))):
        if write:
            with open(OUT[name], "w", encoding="utf-8") as f:
                f.write(text)
        with open(OUT[name], encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{name}.csv is not the extract of the source")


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
