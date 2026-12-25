#!/usr/bin/env python3
"""The hands of neighbouring units in polypropylene, and its melting point: tables of three open papers.

usage:
  python3 -I fetch.py DIR       download the pages of the three papers to DIR, compare their tables with the files, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {
    "barranco2023.html": "https://www.mdpi.com/1420-3049/28/11/4261",
    "xu2019.html": "https://www.mdpi.com/2073-4360/11/4/729",
    "wang2023.html": "https://www.mdpi.com/2073-4360/15/3/555",
}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract", "triads.csv")
    if len(rows) != 9:
        fault(f"{len(rows)} rows and not 9")
    for name in ("triads.csv", "others.csv"):
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings differ")
    for r in rows:
        mm, mr, rr = (float(r[k]) for k in ("mm", "mr", "rr"))
        if not 99.0 <= mm + mr + rr <= 100.2:
            fault(f"{r['sample']}: the three shares add to {mm + mr + rr:.1f}")
        site, end = 2 * rr / mr, 4 * mm * rr / mr**2
        print(f"{r['sample']:<10} sum {mm + mr + rr:5.1f}   2 rr/mr = {site:.2f}   4 mm rr/mr2 = {end:.1f}")
        if not 0.7 < site < 1.2 or not 15 < end < 35:
            fault(f"{r['sample']}: a test of the book has another number")


def rows_of(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    out = []
    for row in re.findall(r"(?s)<tr.*?</tr>", text):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"(?s)<t[dh].*?</t[dh]>", row)]
        out.append([re.sub(r"[,\s%]", "", c) for c in cells])
    return out


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, page in PAGES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(page, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
    cells = rows_of(os.path.join(out, "barranco2023.html"))
    for r in table("extract", "triads.csv"):
        mine = [c for c in cells if c and c[0] == r["sample"]]
        if [r["mmmm"], r["mm"], r["mr"], r["rr"]] not in [c[2:6] for c in mine]:
            fault(f"{r['sample']}: Table 2 has other shares")
        if r["melting"] not in [c[4] for c in mine if len(c) == 8]:
            fault(f"{r['sample']}: Table 3 has another melting point")
        if r["dispersity"] and r["dispersity"] not in [c[4] for c in mine if len(c) == 6]:
            fault(f"{r['sample']}: Table 1 has another dispersity")
    cells = rows_of(os.path.join(out, "xu2019.html"))
    head = next(c for c in cells if c[1:] == ["iPP-1", "iPP-2", "iPP-3"])
    melting = dict(zip(head[1:], next(c for c in cells if c[0].startswith("Tm"))[1:], strict=True))
    pops = rows_of(os.path.join(out, "wang2023.html"))
    for r in table("extract", "others.csv"):
        if r["paper"] == "xu2019":
            if r["mmmm"] != next(c for c in cells if c[0] == r["sample"])[1] or r["melting"] != melting[r["sample"]]:
                fault(f"{r['sample']}: the paper has other numbers")
            continue
        mine = [c for c in pops if c and c[0] == r["sample"]]
        if r["melting"] not in [c[3] for c in mine if len(c) == 5]:
            fault(f"{r['sample']}: Table 4 has another melting point")
        if r["mmmm"] and r["mmmm"] not in [str(float(c[1])) for c in mine if len(c) == 10]:
            fault(f"{r['sample']}: Table 6 has another share")
        cat = [c for c in pops if c and c[0] == r["sample"].replace("PP", "Cat")]
        if r["dispersity"] not in [c[-1] for c in cat]:
            fault(f"{r['sample']}: Table 3 has another dispersity")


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
