#!/usr/bin/env python3
"""pH and sulfate of the rain in the United States, read from the yearly grids of the National Atmospheric Deposition Program.

usage:
  python3 -I fetch.py --check                 check the numbers, without the network
  uv run --with pillow fetch.py DIR           get the 98 grids into DIR (about 500 MB), compare with the extract, then check
  uv run --with pillow fetch.py --write DIR   the same, and write the extract

Source: https://nadp.slh.wisc.edu/maps-data/ntn-gradient-maps/, public domain. Date of the first download: 2026-12-24.
"""

import csv
import io
import math
import os
import sys
import time
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://nadp.slh.wisc.edu/filelib/maps/NTN/grids/%d/%s"
PLACES = [("Hubbard Brook, New Hampshire", 43.94, -71.70), ("Adirondacks, New York", 43.97, -74.22),
          ("Pittsburgh, Pennsylvania", 40.44, -80.00), ("Columbus, Ohio", 39.96, -83.00), ("Atlanta, Georgia", 33.75, -84.39),
          ("Minneapolis, Minnesota", 44.98, -93.27), ("Denver, Colorado", 39.74, -104.99), ("Seattle, Washington", 47.60, -122.30)]
MAPS = (1985, 2025)
STEP = 40000
IONS = (("Ca", 1), ("Mg", 1000), ("Na", 1000), ("K", 1000), ("NH4", 1), ("NO3", 1), ("Cl", 1), ("SO4", 1))  # some grids are in micrograms
ION_YEARS = (1985, 2024)
NO_PH = (2017, 2022)  # two files of pH with a fault, see CITATION.md
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def names(year):
    """The names of the two files of a year. The pH files changed their name with the years."""
    if year <= 2011 or year == 2022:
        ph = "pH_conc_%d.zip"
    else:
        ph = "ph_%d.zip" if year == 2012 else "pH_%d.zip"
    return ph % year, "SO4_conc_%d.zip" % year


# Albers' equal-area projection on the ellipsoid GRS 80, parallels 29.5 and 45.5, middle 96 west, origin 23 north.
A, F = 6378137.0, 1 / 298.257222101
E2 = 2 * F - F * F
E = math.sqrt(E2)


def _m(p):
    return math.cos(p) / math.sqrt(1 - E2 * math.sin(p) ** 2)


def _q(p):
    s = math.sin(p)
    return (1 - E2) * (s / (1 - E2 * s * s) - math.log((1 - E * s) / (1 + E * s)) / (2 * E))


P1, P2 = math.radians(29.5), math.radians(45.5)
N = (_m(P1) ** 2 - _m(P2) ** 2) / (_q(P2) - _q(P1))
C = _m(P1) ** 2 + N * _q(P1)


def metres(lat, lon):
    rho = A * math.sqrt(C - N * _q(math.radians(lat))) / N
    zero = A * math.sqrt(C - N * _q(math.radians(23.0))) / N
    t = N * math.radians(lon + 96)
    return rho * math.sin(t), zero - rho * math.cos(t)


class Grid:
    def __init__(self, path):
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        with zipfile.ZipFile(path) as z:
            tif = max((n for n in z.namelist() if n.lower().endswith(".tif")), key=lambda n: z.getinfo(n).file_size)
            self.image = Image.open(io.BytesIO(z.read(tif)))
        tags = self.image.tag_v2
        self.size, self.origin = tags[33550], tags[33922]
        if abs(tags[34736][2] - 23) > 0.01:
            fault("another projection in " + path)

    def at(self, x, y, top=100):
        i, j = int((x - self.origin[3]) / self.size[0]), int((self.origin[4] - y) / self.size[1])
        if not (0 <= i < self.image.size[0] and 0 <= j < self.image.size[1]):
            return None
        v = self.image.getpixel((i, j))
        return v if 0 < v < top else None


def get(folder, year, name):
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        ask = urllib.request.Request(BASE % (year, name), headers={"User-Agent": "handbook-reader/1.0"})
        with urllib.request.urlopen(ask, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(3)
    return path


def make(folder):
    one = io.StringIO()
    w = csv.writer(one, lineterminator="\n")
    w.writerow(["place", "latitude", "longitude", "year", "ph", "sulfate_mg_l"])
    rows, maps = [], {}
    for year in range(1985, 2026):
        ph, so4 = (Grid(get(folder, year, n)) for n in names(year))
        for place, lat, lon in PLACES:
            p, s = ph.at(*metres(lat, lon)), so4.at(*metres(lat, lon))
            rows.append([place, lat, lon, year, "" if year in NO_PH else "%.2f" % p, "%.2f" % s])
        if year in MAPS:
            for j in range(75):
                for i in range(116):
                    x, y = -2350000 + i * STEP, 3150000 - j * STEP
                    v = ph.at(x, y)
                    if v is not None:
                        maps.setdefault((x // 1000, y // 1000), {})[year] = "%.2f" % v
    order = [p[0] for p in PLACES]
    w.writerows(sorted(rows, key=lambda r: (order.index(r[0]), r[3])))
    two = io.StringIO()
    w = csv.writer(two, lineterminator="\n")
    w.writerow(["x_km", "y_km"] + ["ph_%d" % y for y in MAPS])
    for x, y in sorted(maps, key=lambda k: (-k[1], k[0])):
        w.writerow([x, y] + [maps[x, y].get(k, "") for k in MAPS])
    three = io.StringIO()
    w = csv.writer(three, lineterminator="\n")
    w.writerow(["place", "year", "ion", "mg_l"])
    place, lat, lon = PLACES[0]
    for year in ION_YEARS:
        for ion, part in IONS:
            grid = Grid(get(folder, year, "%s_conc_%d.zip" % (ion, year)))
            w.writerow([place, year, ion, "%.3f" % (grid.at(*metres(lat, lon), top=1000) / part)])
    return {"places.csv": one.getvalue(), "map-ph.csv": two.getvalue(), "ions.csv": three.getvalue()}


def check():
    with open(os.path.join(HERE, "extract", "places.csv"), newline="", encoding="utf-8") as f:
        rows = {(r["place"].split(",")[0], int(r["year"])): r for r in csv.DictReader(f)}
    if len(rows) != 41 * len(PLACES):
        fault("%d rows" % len(rows))
    for place, year, ph in (("Hubbard Brook", 1985, 4.34), ("Hubbard Brook", 2024, 5.20), ("Seattle", 1985, 5.32)):
        if abs(float(rows[place, year]["ph"]) - ph) > 0.011:
            fault("%s %d: pH %s" % (place, year, rows[place, year]["ph"]))
    for r in rows.values():
        if (int(r["year"]) in NO_PH) != (r["ph"] == ""):
            fault("the pH of %s in %s should be there, or should not" % (r["place"], r["year"]))
        if not (4 < float(r["ph"] or 5) < 7 and 0 < float(r["sulfate_mg_l"]) < 5):
            fault("a value of %s in %s" % (r["place"], r["year"]))
    charge = {"Ca": 20.04, "Mg": 12.15, "Na": 22.99, "K": 39.10, "NH4": 18.04, "NO3": -62.00, "Cl": -35.45, "SO4": -48.03}
    with open(os.path.join(HERE, "extract", "ions.csv"), newline="", encoding="utf-8") as f:
        ions = list(csv.DictReader(f))
    for year in ION_YEARS:
        gap = sum(1000 * float(r["mg_l"]) / charge[r["ion"]] for r in ions if int(r["year"]) == year)
        gap += 10 ** (6 - float(rows["Hubbard Brook", year]["ph"]))
        if abs(gap) > 7:
            fault("the charges of %d have a gap of %.1f micromoles in a litre" % (year, gap))


def main(args):
    rest = [a for a in args if not a.startswith("--")]
    if rest:
        os.makedirs(rest[0], exist_ok=True)
        for name, text in make(rest[0]).items():
            path = os.path.join(HERE, "extract", name)
            if "--write" in args:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(text)
            elif open(path, encoding="utf-8", newline="").read() != text:
                fault(name + " differs from the source")
    check()
    print("%d faults" % len(faults))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
