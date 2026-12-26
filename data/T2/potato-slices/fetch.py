"""Fetch the source of the data set potato-slices and check the numbers.

I. Boutelba, S. Zid, P. Glouannec, A. Magueresse and S. Youcef-ali, "Experimental data on convective drying of potato samples
with different thickness", Data in Brief 18, 1567-1575 (2018), doi:10.1016/j.dib.2018.04.065, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download the text of the article to DIR, read Tables 1, 3, 4 and 5, compare them with the extract, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the two files in extract/ from the tables

The address is the article in Europe PMC, PMC5998751, as XML. Date of the first download: 2026-12-26.

The checks: the masses never grow, the readings come every 30 minutes, and the first mass of each slice is the one of Table 1.
"""

import csv
import html
import os
import re
import sys
import urllib.request

URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5998751/fullTextXML"
PAGE = "PMC5998751.xml"
HERE = os.path.dirname(os.path.abspath(__file__))
SLICES = os.path.join(HERE, "extract", "slices.csv")
READINGS = os.path.join(HERE, "extract", "readings.csv")
HEADS = {
    SLICES: "slice,thickness_mm,width_mm,length_mm,mass_g,air_C,air_m_per_s,humidity_percent",
    READINGS: "slice,time_min,air_C,centre_C,surface_C,mass_g",
}
# The order of the columns after the time: the first table has the centre last.
COLUMNS = {1: ("air", "left", "right", "surface", "centre", "mass"), 2: ("air", "centre", "left", "right", "surface", "mass")}
COLUMNS[3] = COLUMNS[2]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def cells(table):
    """The cells of a table of the article as text, row by row."""
    return [
        [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, re.S)]
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)
    ]


def read_article(path):
    """The two files of the extract as text."""
    with open(path, encoding="utf-8") as f:
        tables = re.findall(r'<table-wrap id="[^"]*".*?</table-wrap>', f.read(), re.S)
    tables = {re.search(r"<label>(.*?)</label>", t).group(1): cells(t) for t in tables if "<label>" in t}
    slices, readings = [HEADS[SLICES]], [HEADS[READINGS]]
    for r in tables["Table 1"][1:]:
        number, air, speed, humidity, thickness, width, length, mass = r
        slices.append(",".join((number, thickness, width, length, mass, air, speed, humidity)))
    for n in (1, 2, 3):
        for r in tables[f"Table {n + 2}"]:
            if r and re.fullmatch(r"\d+", r[0]):
                v = dict(zip(COLUMNS[n], r[1:], strict=True))
                readings.append(",".join((str(n), r[0], v["air"], v["centre"], v["surface"], v["mass"])))
    return {SLICES: "\n".join(slices) + "\n", READINGS: "\n".join(readings) + "\n"}


def check():
    with open(SLICES, encoding="utf-8") as f:
        first = {r["slice"]: float(r["mass_g"]) for r in csv.DictReader(f)}
    with open(READINGS, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(first) != 3 or len(rows) != 84:
        fault(f"{len(first)} slices and {len(rows)} readings, want 3 and 84")
        return
    for n, start in first.items():
        mine = [r for r in rows if r["slice"] == n]
        mass = [float(r["mass_g"]) for r in mine]
        if mass[0] != start:
            fault(f"slice {n} begins with {mass[0]} g, and Table 1 has {start} g")
        if any(b > a for a, b in zip(mass, mass[1:], strict=False)):
            fault(f"slice {n} gets heavier")
        if [int(r["time_min"]) for r in mine] != [30 * i for i in range(len(mine))]:
            fault(f"slice {n}: the readings do not come every 30 minutes")
    print("3 slices and 84 readings; the masses never grow, and they begin with the masses of Table 1")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    for name, text in read_article(path).items():
        if write:
            with open(name, "w", encoding="utf-8") as f:
                f.write(text)
        with open(name, encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{os.path.basename(name)} is not what the article has")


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
