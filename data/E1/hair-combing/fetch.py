#!/usr/bin/env python3
"""Pieces that break off hair under a comb, and the pH at which the charge of hair is zero, from two open papers.

usage:
  python3 -I fetch.py DIR       download the two papers to DIR, look for each number in them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "https://www.ebi.ac.uk/europepmc/webservices/rest/{}/fullTextXML"
SOURCES = {"davies2026.xml": "PMC13068040", "tham2026.xml": "PMC13068045"}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name, folder="extract"):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pieces(row, strokes):
    """The number of pieces after so many strokes, from the curve of the authors."""
    a, b, c = (float(row[k]) for k in ("ln_N0", "ln_Nend", "ln_alpha"))
    return math.exp(b - (b - a) * math.exp(-strokes / math.exp(c)))


def check():
    for name in ("fits", "zero-points"):
        if table(name) != table(name, "typed-again"):
            fault(f"{name}: the two typings differ")
    rows = {r["sample"]: r for r in table("fits")}
    if len(rows) != 6:
        fault(f"{len(rows)} kinds of hair and not 6")
    for name, r in rows.items():
        for x, low, high in (("ln_N0", "N0_low", "N0_high"), ("ln_Nend", "Nend_low", "Nend_high")):
            m, q = float(r[x]), float(r[x + "_q95"])
            for want, have in ((math.exp(m - q), float(r[low])), (math.exp(m + q), float(r[high]))):
                # the paper has whole pieces, and 0 where the logarithms give 0.97
                if abs(want - have) > 1 + 0.01 * want:
                    fault(f"{name}: {x} gives {want:.1f}, and the paper has {have:.0f}")
        print(name, " ".join(f"{pieces(r, c):.1f}" for c in (250, 1000, 5000)))
    end = {k: pieces(r, 5000) for k, r in rows.items()}
    print(f"coat: {end['UT'] / end['UTSC']:.0f} and {end['BL'] / end['BLSC']:.0f} times fewer; bleach: {end['BL'] / end['UT']:.1f} times more")
    zero = {r["conditioner"]: float(r["zero_point_pH"]) for r in table("zero-points")}
    if not zero["4"] < zero["0"] < zero["2"] < zero["3"] < zero["1"]:
        fault("the order of the zero points is not that of the paper")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    text = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, number in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(PAPER.format(number), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            raw = f.read()
        if hashlib.sha256(raw).hexdigest() != want[name]:
            print(f"note: {name} is not the file of 2026-12-23, so each number is looked for again")
        text[name] = re.sub(r"<[^>]*>", "", raw.decode("utf-8")).replace("\u2212", "-")
    for r in table("fits"):
        for k in ("ln_N0", "ln_Nend", "ln_alpha"):
            if r[k] not in text["davies2026.xml"]:
                fault(f"{r['sample']}: {r[k]} is not in the paper")
    for r in table("zero-points"):
        if r["zero_point_pH"] not in text["tham2026.xml"]:
            fault(f"conditioner {r['conditioner']}: {r['zero_point_pH']} is not in the paper")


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
