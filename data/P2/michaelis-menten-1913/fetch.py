"""Fetch the source of the data set michaelis-menten-1913 and check the numbers.

K. A. Johnson and R. S. Goody, "The original Michaelis constant: translation of the 1913 Michaelis-Menten paper",
Biochemistry 50, 8264-8269 (2011), doi:10.1021/bi201284u. Table 1 repeats the last table of L. Michaelis and M. L. Menten,
"Die Kinetik der Invertinwirkung", Biochemische Zeitschrift 49, 333-369 (1913).

usage:
  python3 -I fetch.py DIR       download the page of the paper to DIR, read Table 1, compare it with the extract, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write extract/time-courses.csv from the table

The address is the manuscript of the authors at PubMed Central (PMC3381512). Date of the first download: 2026-12-22.

The check: Michaelis and Menten computed the number `const` of each row from the time and the part that has reacted, with
their formula for the whole curve. We compute it again, so a wrong digit in a row shows. Five rows do not agree; they are
in ODD and in CITATION.md.
"""

import csv
import hashlib
import html
import math
import os
import re
import sys
import urllib.request

URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC3381512/"
PAGE = "PMC3381512.html"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "time-courses.csv")
HEAD = "sucrose_mmol_per_L,t_min,part_reacted,const_per_min,in_mean"
KS, KF, KG = 16.7, 58.8, 91.0                          # mmol/L: sucrose, fructose and glucose on the enzyme
ODD = {("166.7", "8"), ("83", "90.0"), ("41.6", "132.70"), ("41.6", "154.70"), ("20.8", "1372")}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read_table(path):
    """Table 1 as the text of the extract. A constant in square brackets was left out of the mean."""
    with open(path, encoding="utf-8") as f:
        page = f.read()
    runs = {}
    for table in re.findall(r'<table class="content".*?</table>', page, re.S):
        name = re.search(r"Sucrose = ([\d.]+)", table)
        rows = [[html.unescape(re.sub(r"<.*?>", "", c)).strip() for c in re.findall(r"<td.*?</td>", r, re.S)]
                for r in re.findall(r"<tr>.*?</tr>", table, re.S)]
        if name:
            runs[name.group(1)] = [r for r in rows if len(r) == 3]
    lines = [HEAD]
    for s in sorted(runs, key=float):
        lines += [",".join([s, t, p, c.strip("[]"), "0" if c.startswith("[") else "1"]) for t, p, c in runs[s]]
    return "\n".join(lines) + "\n"


def const(s, t, p):
    """The number of a row, from the formula for the whole curve: the product also sits on the enzyme and slows it."""
    return (s * (1 / s + 1 / KF + 1 / KG) * math.log(1 / (1 - p)) + s * p * (1 / KS - 1 / KF - 1 / KG)) / t


def check():
    with open(OUT, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 31:
        fault(f"{len(rows)} rows, want 31")
    mean = []
    for r in rows:
        s, t, p, c = (float(r[k]) for k in HEAD.split(",")[:4])
        away = abs(const(s, t, p) / c - 1) > 0.025
        if away != ((r["sucrose_mmol_per_L"], r["t_min"]) in ODD):
            fault(f"{s} mmol/L at {t} min: the formula gives {const(s, t, p):.4f} and the table has {c}")
        if r["in_mean"] == "1":
            mean.append(c)
    m = sum(mean) / len(mean)
    if abs(m - 0.0454) > 0.0003:
        fault(f"the mean of the constants is {m:.4f} per min, and the paper has 0.0454")
    print(f"{len(rows)} rows; the mean of {len(mean)} constants is {m:.4f} per min, so r_max = {m * KS:.2f} mmol/(L min)")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if got != want.get(PAGE):
        print("note: the page is not the file of 2026-12-22 (the site changes its frame from time to time); the table counts")
    text = read_table(path)
    if write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract is not Table 1 of the paper")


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
