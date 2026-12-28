#!/usr/bin/env python3
"""Gamma lines of the nuclides that Volume P10 names, from the data service of the Live Chart of Nuclides of the International Atomic Energy Agency.

usage:
  python3 -I fetch.py --download FOLDER   get one file for each nuclide from the service, after a look at its robots.txt
  python3 -I fetch.py --write FOLDER      make extract/lines.csv from those files
  python3 -I fetch.py --check FOLDER      make it again and compare; without FOLDER it compares only the check sum

A share is the number of gamma rays of this energy in 100 decays of the nuclide that sends them. For thallium-208 it counts decays of thallium-208, which only
about a third of the bismuth-212 atoms become.
"""

import csv
import hashlib
import io
import os
import sys
import time
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www-nds.iaea.org/relnsd/v1/data?fields=decay_rads&nuclides={}&rad_types=g"
WANTED = {"212pb": (238.6,), "214pb": (295.2, 351.9), "208tl": (510.8, 583.2, 860.6, 2614.5), "214bi": (609.3, 1120.3, 1238.1, 1764.5), "137cs": (661.7,),
          "134cs": (604.7, 795.9), "228ac": (338.3, 911.2, 969.0), "40k": (1460.8,), "60co": (1173.2, 1332.5), "131i": (364.5,), "18f": (511.0,)}


def download(folder):
    robots = urllib.robotparser.RobotFileParser("https://www-nds.iaea.org/robots.txt")
    robots.read()
    for n in WANTED:
        if not robots.can_fetch("*", URL.format(n)):
            sys.exit("robots.txt does not allow this address")
        with urllib.request.urlopen(URL.format(n), timeout=120) as r, open(os.path.join(folder, n + ".csv"), "wb") as f:
            f.write(r.read())
        time.sleep(1)


def table(folder):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(("nuclide", "keV", "keV_uncertainty", "share_percent", "share_uncertainty", "evaluated_until", "read"))
    for n, wanted in WANTED.items():
        with open(os.path.join(folder, n + ".csv"), encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r["energy"] and r["intensity"]]
        for e in wanted:
            r = max((r for r in rows if abs(float(r["energy"]) - e) < 0.2), key=lambda r: float(r["intensity"]))
            w.writerow((n, r["energy"], r["unc_en"], r["intensity"], f"{float(r['unc_i']):.2g}", r["ensdf_publication_cut-off"], r["Extraction_date"]))
    return out.getvalue()


def main():
    way, path = (sys.argv[1:] + ["", ""])[:2]
    target = os.path.join(HERE, "extract", "lines.csv")
    if way == "--download":
        download(path)
    elif way == "--write":
        with open(target, "w", encoding="utf-8") as f:
            f.write(table(path))
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
            for name in ("fetch.py", "extract/lines.csv"):
                with open(os.path.join(HERE, name), "rb") as g:
                    f.write(f"{hashlib.sha256(g.read()).hexdigest()}  {name}\n")
    elif way == "--check":
        with open(target, encoding="utf-8") as f:
            now = f.read()
        with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
            good = hashlib.sha256(now.encode()).hexdigest() + "  extract/lines.csv" in f.read()
        good = good and (not path or table(path) == now)
        print("the same" if good else "DIFFERENT")
        sys.exit(0 if good else 1)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
