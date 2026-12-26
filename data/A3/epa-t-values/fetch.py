#!/usr/bin/env python3
"""Eleven factors of Student from the rules of the United States for the method detection limit.

usage:
  python3 -I fetch.py --check  check the extract by itself, without the network
  python3 -I fetch.py FILE     compare the extract with the page that you have saved from
  https://www.law.cornell.edu/cfr/text/40/appendix-B_to_part_136
"""

import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def below(t, free, steps=2000):
    """The share of the curve of Student below t, by the rule of Simpson."""
    c = math.exp(math.lgamma((free + 1) / 2) - math.lgamma(free / 2)) / math.sqrt(free * math.pi)
    h = t / steps
    y = [c * (1 + (i * h) ** 2 / free) ** (-(free + 1) / 2) for i in range(steps + 1)]
    return 0.5 + h / 3 * (y[0] + y[-1] + 4 * sum(y[1:-1:2]) + 2 * sum(y[2:-1:2]))


def main():
    with open(os.path.join(HERE, "extract", "t99.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    faults = []
    for r in rows:
        t, free = float(r["t99"]), int(r["free"])
        if int(r["blanks"]) != free + 1 or not below(t - 0.0006, free) < 0.99 < below(t + 0.0006, free):
            faults.append(f"{r['blanks']} blanks: {t} does not fit the curve of Student")
    if sys.argv[1:] not in ([], ["--check"]):
        with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", f.read()))
        faults += [f"{r['blanks']} blanks: not found in the page" for r in rows if f" {r['blanks']} {r['free']} {r['t99']} " not in text]
    print("\n".join(faults) or f"{len(rows)} factors, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
