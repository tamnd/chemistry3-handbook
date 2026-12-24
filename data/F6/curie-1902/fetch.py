#!/usr/bin/env python3
"""Weighings and rays from page 27 and 28 of the thesis of Marie Curie, in the English print of 1904.

usage:
  python fetch.py --check     check the tables, without the network
  python fetch.py FOLDER      get the text of the scan into FOLDER, and look for the weights in it
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "radioactivesubst00curi_djvu.txt"
URL = "https://archive.org/download/radioactivesubst00curi/" + SOURCE
AG, CL = 107.8, 35.4
SLIP = ("1", "II")        # see CITATION.md
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("weighings")
    if len(rows) != 7:
        fault("there are not seven weighings")
    worst, pure = 0, []
    for r in rows:
        m = 2 * (AG + CL) * float(r["chloride_g"]) / float(r["silver_chloride_g"]) - 2 * CL
        off = abs(m - float(r["m_printed"]))
        if (r["portion"], r["row"]) == SLIP:
            if not 1.9 < off < 2.1:
                fault(f"the known slip is {off:.2f} and not 2.0")
            continue
        worst = max(worst, off)
        if off > 0.11:
            fault(f"portion {r['portion']}, row {r['row']}: {m:.2f} against {r['m_printed']}")
        if r["portion"] == "2":
            pure.append(m)
    if abs(sum(pure) / 3 - 225) > 0.1:
        fault("the mean of the pure salt is not 225")
    if len(table("rays")) != 7:
        fault("there are not seven rows of rays")
    print(f"7 weighings; six agree with their result to {worst:.2f}, and the mean of the pure salt is {sum(pure) / 3:.2f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    ask = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    raw = urllib.request.urlopen(ask, timeout=600).read()
    with open(os.path.join(out, SOURCE), "wb") as f:
        f.write(raw)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {n: h for h, n in (line.split() for line in f)}
    if want.get(SOURCE) != hashlib.sha256(raw).hexdigest():
        fault("the text of the scan is not the one that was read")
    text = raw.decode("utf-8", "replace")
    for r in table("weighings"):
        for key in ("chloride_g", "silver_chloride_g"):
            if r[key].replace(".", "*") not in text:
                print(f"{r[key]} is damaged in the text of the scan; look at the picture of page 28")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
