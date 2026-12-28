"""Fetch the source of the data set gluten-of-wheat and compare each number with it.

M. C. Fiore and others, "High-Throughput Genotype, Morphology, and Quality Traits Evaluation for the Assessment of Genetic Diversity of
Wheat Landraces from Sicily", Plants 8, 116 (2019), doi:10.3390/plants8050116, licence CC BY 4.0. The numbers are from Table 1.

usage:
  python3 -I fetch.py DIR       download the page to DIR, take the table out of it, compare, then check
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-27.
"""

import csv
import html
import os
import re
import sys
import urllib.request

URL = "https://www.mdpi.com/2223-7747/8/5/116"
PAGE = "fiore.html"
HERE = os.path.dirname(os.path.abspath(__file__))


def rows():
    with open(os.path.join(HERE, "extract", "wheats.csv"), encoding="utf-8") as f:
        return [(r["line"], *(float(r[k]) for k in ("protein_percent", "wet_gluten_percent", "dry_gluten_percent", "water_percent"))) for r in csv.DictReader(f)]


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        table = next(t for t in re.findall(r"(?s)<table.*?</table>", f.read()) if "luten" in t)
    found = []
    for line in re.findall(r"(?s)<tr.*?</tr>", table)[1:]:
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"(?s)<t[dh].*?</t[dh]>", line)]
        found.append((cells[0], *(float(c.split("±")[0].replace(",", ".")) for c in cells[4:8])))
    return [f"the page has {a}, the file has {b}" for a, b in zip(found, rows()) if a != b] + ([] if len(found) == len(rows()) else ["not the same number of rows"])


def check():
    table = rows()
    faults = [] if len(table) == 32 else [f"{len(table)} rows and not 32"]
    faults += [f"{r[0]}: the water is not wet minus dry" for r in table if abs(r[2] - r[3] - r[4]) > 1.0]
    ratio = [r[2] / r[3] for r in table]
    share = [r[3] / r[1] for r in table]
    print(f"wet over dry gluten: {min(ratio):.2f} to {max(ratio):.2f}, mean {sum(ratio) / 32:.2f}")
    print(f"dry gluten over protein: {min(share):.2f} to {max(share):.2f}, mean {sum(share) / 32:.2f}")
    return faults


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    faults = ([] if args[0] == "--check" else fetch(args[0])) + check()
    for text in faults:
        print("fault:", text)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
