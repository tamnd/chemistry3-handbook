#!/usr/bin/env python3
"""Pentads of polypropylene: four computed chains, and tables of two open papers.

usage:
  python3 -I fetch.py DIR       download the pages of the two papers to DIR, compare their tables with the files, then check the numbers
  python3 -I fetch.py --write   write computed.csv again from the two rules, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-28.
"""

import csv
import html
import itertools
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {
    "li2026pentads.html": "https://pmc.ncbi.nlm.nih.gov/articles/PMC13211078/",
    "boggioni2017.html": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6418994/",
}
PENTADS = ("mmmm", "mmmr", "rmmr", "mmrr", "mmrm+rmrr", "rmrm", "rrrr", "mrrr", "mrrm")
# the chains of the lab: name, rule, chance
CHAINS = (("A", "site", 0.92), ("B", "end", 0.90), ("C", "end", 0.15), ("D", "coin", 0.50))
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def named(steps):
    """A window of four steps has the same name from both ends. Two names are one line in most spectra."""
    k = "".join(steps)
    k = next((n for n in PENTADS if n in (k, k[::-1])), k)
    return "mmrm+rmrr" if k in ("mmrm", "mrmm", "rmrr", "rrmr") else k


def shares(rule, chance):
    """The shares of the nine windows, by going through every window of five units."""
    out = dict.fromkeys(PENTADS, 0.0)
    if rule == "end":                                                   # each step is m with the chance, whatever stood before
        for w in itertools.product("mr", repeat=4):
            out[named(w)] += chance ** w.count("m") * (1 - chance) ** w.count("r")
        return out
    for w in itertools.product((0, 1), repeat=5):                       # each unit is right with the chance, whatever stood before
        steps = ["m" if a == b else "r" for a, b in itertools.pairwise(w)]
        out[named(steps)] += chance ** w.count(0) * (1 - chance) ** w.count(1)
    return out


def computed():
    return [{"chain": name, "marked": "computed", **{k: f"{100 * v:.1f}" for k, v in shares(rule, chance).items()}} for name, rule, chance in CHAINS]


def check():
    if table("computed.csv") != computed():
        fault("computed.csv is not what the two rules give")
    for s in (0.5, 0.8, 0.95, 0.99):
        d = shares("site", s)
        if abs(d["mmmr"] - d["mmrr"]) > 1e-12 or abs(d["mmmr"] - 2 * d["mrrm"]) > 1e-12:
            fault("one error does not give 2 : 2 : 1")
    rows = table("measured-surface.csv")
    if len(rows) != 8:
        fault(f"{len(rows)} samples and not 8")
    for r in rows:
        v = {k: float(r[k]) for k in r if k != "sample"}
        total = sum(v.values())
        print(f"{r['sample']:<5} sum {total:6.2f}   mmmr : mmrr : mrrm = {v['mmmr'] / v['mrrm']:.2f} : {v['mmrr'] / v['mrrm']:.2f} : 1")
        if not 98.0 <= total <= 100.5:
            fault(f"{r['sample']}: the shares add to {total:.2f}")
    if len(table("measured-one-site.csv")) != 11:
        fault("measured-one-site.csv has not 11 rows")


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
            request = urllib.request.Request(page, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
    cells = rows_of(os.path.join(out, "li2026pentads.html"))
    for r in table("measured-surface.csv"):
        mine = [c[1:9] for c in cells if len(c) >= 9 and c[0].endswith(r["sample"])]
        if [r[k] for k in ("mmmm", "mmmr", "rmmr", "mmrr", "rmrm", "rrrr", "mrrr", "mrrm")] not in mine:
            fault(f"{r['sample']}: Table 3 has other shares")
    cells = rows_of(os.path.join(out, "boggioni2017.html"))
    for r in table("measured-one-site.csv"):
        mine = [c for c in cells if c and re.sub(r"\D.*", "", c[0]) == r["entry"]]
        flat = [x for c in mine for x in c[1:]]
        for k in ("temperature", "mass", "dispersity", "rrrr", "mmmm", "rmrr", "rmmr"):
            if not any(re.fullmatch(r"-?\d+(\.\d+)?", x) and float(x) == float(r[k]) for x in flat):
                fault(f"entry {r['entry']}: no {k} of {r[k]} in the tables")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] == "--write":
        with open(os.path.join(HERE, "extract", "computed.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["chain", "marked", *PENTADS], lineterminator="\n")
            w.writeheader()
            w.writerows(computed())
    elif args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
