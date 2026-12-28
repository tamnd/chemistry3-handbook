#!/usr/bin/env python3
"""The wave of carbon monoxide by four methods in one set, copied from CCCBDB. For Chapter 12 of volume Q2.

usage:
  python fetch.py --check      check the table. Only the standard library, no network
  python fetch.py --cut FILE   take the numbers from the page "vibrational frequencies" of carbon monoxide that was saved before
"""

import csv
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "extract", "waves.csv")
SET, METHODS = "cc-pVTZ", ("HF", "PBE", "B3LYP", "CCSD(T)")
THERE = {"PBE": "PBEPBE"}                    # the name of the source: exchange and correlation both by PBE


def cut(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        page = f.read()
    head, found = [], {}
    for t in re.findall(r"<tr.*?(?=<tr|</table)", page, re.S | re.I):
        r = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip() for c in re.findall(r"<t[dh].*?(?=<t[dh]|$)", t, re.S | re.I)]
        if r[:2] == ["", ""] and len(r) > 5:
            head = r[2:]
        elif SET in head and len(r) in (len(head) + 1, len(head) + 2):
            found.setdefault(r[-len(head) - 1], r[len(r) - len(head) + head.index(SET)])
    with open(PATH, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["method", "set", "wave_per_cm"])
        w.writerows([m, SET, found[THERE.get(m, m)]] for m in METHODS)


def check():
    with open(PATH, encoding="utf-8", newline="") as f:
        wave = {r["method"]: int(r["wave_per_cm"]) for r in csv.DictReader(f)}
    assert tuple(wave) == METHODS
    band, spring = 2169.81358 - 2 * 13.28831, 2169.81358            # data/Q1/diatomic-constants
    errors = {m: (round(v - band), round(v - spring)) for m, v in wave.items()}
    print("computed minus band, computed minus perfect spring:", errors)
    assert errors == {"HF": (282, 255), "PBE": (-16, -43), "B3LYP": (69, 42), "CCSD(T)": (10, -17)}


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
    check()
