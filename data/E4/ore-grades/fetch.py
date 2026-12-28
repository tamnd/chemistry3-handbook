#!/usr/bin/env python3
"""Grade and size of ore deposits, and the reserves of copper.

usage:
  python3 -I fetch.py --download DIR   get the nine PDF files into DIR, after a look at the robots.txt of the host
  python3 -I fetch.py --check [DIR]    check the typed numbers; with DIR also against the text of the files,
                                       made with: pdftotext -layout models.pdf models.txt (and the same for the others)

Without DIR the check needs no network. It computes the ppm of the metal again from the printed grade, and asks
whether the copper mined in seven years and the reserves have a sensible size.
"""

import csv
import itertools
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [("models.pdf", "https://pubs.usgs.gov/bul/1693/report.pdf"),
         ("porphyry.pdf", "https://pubs.usgs.gov/sir/2010/5070/b/pdf/SIR10-5070B.pdf")]
FILES += [(f"copper{y}.pdf", f"https://pubs.usgs.gov/periodicals/mcs{y}/mcs{y}-copper.pdf") for y in range(2020, 2027)]
AGENT = {"User-Agent": "textbook-check/1.0"}
FIRST = 15                                # printed page 1 is the page with this number, counted from 0
SHARE = {"WO3": 183.84 / (183.84 + 3 * 15.999), "Cr2O3": 2 * 51.996 / (2 * 51.996 + 3 * 15.999)}


def download(folder):
    for name, url in FILES:
        host = urllib.parse.urlsplit(url)
        robots = urllib.robotparser.RobotFileParser()
        with urllib.request.urlopen(urllib.request.Request(f"{host.scheme}://{host.netloc}/robots.txt", headers=AGENT), timeout=60) as r:
            robots.parse(r.read().decode("utf-8", "replace").splitlines())
        if not robots.can_fetch(AGENT["User-Agent"], url):
            sys.exit(f"robots.txt does not allow {url}")
        with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=300) as r, open(os.path.join(folder, name), "wb") as f:
            f.write(r.read())
        time.sleep(3)


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def inside(ores, copper):
    """The checks that need no source."""
    bad = []
    for r in ores:
        v = float(r["grade_mean"])
        v = 10 ** v if r["grade_kind"].startswith("log10") else v
        v *= SHARE.get(r["substance"], 1) * (1 if r["grade_kind"].endswith("g/t") else 1e4)
        if abs(v / float(r["metal_ppm"]) - 1) > 1e-3:
            bad.append(f"{r['model']}, {r['metal']}: the grade is {v:.4g} ppm and not {r['metal_ppm']}")
    if sum(r["in_the_table"] == "yes" for r in ores) != 8:
        bad.append("not eight rows for the table")
    for a, b in itertools.pairwise(copper):
        if int(b["edition"]) != int(a["edition"]) + 1 or not 0.9 < float(b["mined_Mt"]) / float(a["mined_Mt"]) < 1.1:
            bad.append(f"the row of {b['edition']} does not go on from the row before")
    if any(int(r["edition"]) != int(r["year"]) + 1 for r in copper):
        bad.append("a year does not belong to its edition")
    return bad


def text(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8", errors="replace") as f:
        return f.read()


def outside(ores, copper, folder):
    """Each number once more in the text of the source. The scan has spaces inside of numbers, so all spaces go,
    and it reads one dot as a bullet."""
    bad = []
    pages = text(folder, "models.txt").split("\f")
    for r in ores:
        page = re.sub(r"\s", "", pages[int(r["page"]) + FIRST]).replace("•", ".")
        for what in ("grade", "tonnage_log10"):
            n = r["grade_n" if what == "grade" else "tonnage_n"]
            want = [r[f"{what}_mean"], r[f"{what}_sd"]]
            found = "".join("0?" + re.escape(x[1:]) if x.startswith("0") else re.escape("-") + "0?" + re.escape(x[2:]) if x.startswith("-0") else re.escape(x)
                            for x in want)
            if not re.search(found + n, page):
                bad.append(f"{r['model']}, {r['metal']}: {what} {want} {n} is not on page {r['page']}")
    if not re.search(r"422 PCDs was 0\.44 percent copper", text(folder, "porphyry.txt")):
        bad.append("0.44 percent of 422 deposits is not in the report on porphyry copper")
    for k, r in enumerate(copper):
        sheet = text(folder, f"copper{r['edition']}.txt")
        world = re.search(r"World total[^\n]*", sheet).group().replace(",", "")
        numbers = [int(x) for x in re.findall(r"\d+", re.sub(r"\(\w+\)", "", world))]
        if int(r["reserves_Mt"]) * 1000 not in numbers:
            bad.append(f"{r['edition']}: reserves {r['reserves_Mt']} are not in {world}")
        later = text(folder, f"copper{copper[min(k + 1, 6)]['edition']}.txt")
        world = re.search(r"World total[^\n]*", later).group().replace(",", "")
        if str(round(float(r["mined_Mt"]) * 1000)) not in world.split():
            bad.append(f"{r['year']}: {r['mined_Mt']} is not in {world}")
    return bad


def main():
    way, folder = (sys.argv[1:] + ["", ""])[:2]
    if way == "--download" and folder:
        download(folder)
    elif way == "--check":
        ores, copper = rows("ore-types.csv"), rows("copper-reserves.csv")
        bad = inside(ores, copper) + (outside(ores, copper, folder) if folder else [])
        print("\n".join(bad) or "the numbers fit together")
        sys.exit(1 if bad else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
