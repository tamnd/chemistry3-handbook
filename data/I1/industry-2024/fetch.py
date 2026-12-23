"""Fetch the sheets of the USGS on twelve elements and compare them with our copy.

Source: US Geological Survey, Mineral Commodity Summaries 2025, one sheet of two pages for each commodity, and the sheets on
lithium and phosphate rock of 2020 and 2022.

usage:
  python3 -I fetch.py DIR      download the sheets to DIR, check their sums and look for each number in the text of the sheet
                               (needs the program pdftotext)
  python3 -I fetch.py --check  check the numbers of the chapter only, without the network

Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import os
import re
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://pubs.usgs.gov/periodicals/mcs{}/{}"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def shares():
    """For each sheet: (the element, the largest country, its share of the sum of the rows, the sum of the squared shares)."""
    out = {}
    for t in read("totals.csv"):
        rows = [(r["country"], float(r["y2024"])) for r in read("producers.csv") if r["sheet"] == t["sheet"]]
        whole = sum(v for _, v in rows)
        land = [(v / whole, c) for c, v in rows if c != "Other countries"]
        top = max(land)
        out[t["sheet"]] = (t["element"], top[1], top[0], sum(s * s for s, _ in land))
    return out


def check():
    s = shares()
    for t in read("totals.csv"):
        whole = sum(float(r["y2024"]) for r in read("producers.csv") if r["sheet"] == t["sheet"])
        if abs(whole / float(t["world_2024"]) - 1) > 0.04:
            fault(f"{t['sheet']}: the rows give {whole:g}, and the world total is {t['world_2024']}")
    want = {"aluminum": ("China", 60, 0.37), "phosphate": ("China", 46, 0.25), "sulfur": ("China", 22, 0.09), "lithium": ("Australia", 37, 0.23),
            "gallium": ("China", 98, 0.97), "helium": ("United States", 44, 0.33), "fluorspar": ("China", 62, 0.42), "antimony": ("China", 58, 0.38),
            "tin": ("China", 23, 0.13), "indium": ("China", 71, 0.53), "iodine": ("Chile", 67, 0.52), "potash": ("Canada", 31, 0.18)}
    for sheet, (land, percent, square) in want.items():
        _, c, part, h = s[sheet]
        if c != land or round(100 * part) != percent or abs(h - square) > 0.0051:
            fault(f"{sheet}: the chapter says {land}, {percent} percent and {square}; the rows give {c}, {100 * part:.1f} and {h:.3f}")
    years = {(r["sheet_of"], r["sheet"]): round(float(r["reserves_t"]) / float(r["production_t"])) for r in read("lithium-and-phosphate.csv")}
    if years != {("2020", "lithium"): 221, ("2022", "lithium"): 220, ("2025", "lithium"): 125, ("2020", "phosphate"): 288, ("2022", "phosphate"): 323, ("2025", "phosphate"): 308}:
        fault(f"reserves over production: {years}")
    print(f"{len(s)} elements were checked")


def rows_of(text):
    """The part of the sheet with the world table, on one line and without the signs of the footnotes."""
    text = text[re.search(r"World (Mine|Smelter|Refinery|Low-Purity)? ?Production", text).start():]
    text = text[:text.index("World Resources")]
    return re.sub(r"\s+", " ", text)


def find(text, land, value):
    """True when the row of the country has the value as its number of 2024, the second one. A digit before it is a footnote."""
    number = f"{int(value):,}"
    for m in re.finditer(re.escape(land) + r"\d{0,2}\s?e?\s(?=(.{0,60}))", text):
        words = [w for w in m[1].split() if w != "e"]
        if any(re.fullmatch(r"\d?\d?" + re.escape(number), w) for w in words[1:4]):
            return True
    return False


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    texts = {}
    for name in (n for n in want if n.endswith(".pdf")):
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(SITE.format(name[3:7], name), headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(2)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} has another sum than on the first day")
        texts[name] = rows_of(subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout)
    seen = 0
    for r in read("producers.csv"):
        text = texts[f"mcs2025-{r['sheet']}.pdf"]
        if (r["sheet"], r["country"]) == ("helium", "United States"):     # two rows of the sheet
            good = "natural gas) 64 68" in text and "Field) 18 13" in text and float(r["y2024"]) == 81
        else:
            good = find(text, r["country"], r["y2024"])
        seen += good
        if not good:
            fault(f"{r['sheet']}: the row of {r['country']} has no {r['y2024']}")
    for t in read("totals.csv"):
        if not find(texts[f"mcs2025-{t['sheet']}.pdf"], "World total (rounded)", t["world_2024"]):
            fault(f"{t['sheet']}: no world total {t['world_2024']}")
    for r in read("lithium-and-phosphate.csv"):
        text, k = texts[f"mcs{r['sheet_of']}-{r['sheet']}.pdf"], 1 if r["sheet"] == "lithium" else 1000
        last = text[text.index("World total (rounded)"):]
        if f"{int(r['production_t']) // k:,}" not in last or f"{int(r['reserves_t']) // k:,}" not in last:
            fault(f"{r['sheet']} {r['sheet_of']}: a number is not in the sheet")
    print(f"{seen} rows of countries were found in the sheets")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
