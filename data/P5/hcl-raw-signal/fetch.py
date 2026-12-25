#!/usr/bin/env python3
"""Compute the raw signal of hydrogen chloride of P5, Chapter 12, and the spectra that come out of it.

usage:
  python fetch.py --check    compute the tables again and compare them with extract/
  python fetch.py --write    write extract/

Nothing is fetched. The light, the lines and the signal are those of figs/P5/_p5_12.py. A computer may round the last digit differently,
so the check lets each number differ by one unit of its last place.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "figs" / "P5"))

import _p5_12 as m

ONE = 20e-6             # the noise of one scan for each reading, as a part of the spike
SCANS = 16
WAYS = (m.EIGHTH, 2 * m.EIGHTH, m.HALF, m.ALL)


def write(name, rows):
    with open(HERE / "extract" / name, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def same(name, rows):
    """Whether a table of extract/ is the computed one, up to one unit in the last place."""
    with open(HERE / "extract" / name, newline="", encoding="utf-8") as f:
        old = list(csv.reader(f))
    if len(old) != len(rows) or tuple(old[0]) != rows[0]:
        return False
    return all(float(a[0]) == float(b[0]) and all(abs(int(x) - y) <= 1 for x, y in zip(a[1:], b[1:], strict=True))
               for a, b in zip(old[1:], rows[1:], strict=True))


def brightness(nu, raw, n):
    """The way back at one wavenumber, as the lab does it: each reading times its weight times the trial wave."""
    a = np.arange(n)
    weight = 0.5 + 0.5 * np.cos(np.pi * a / n)
    weight[0] = 0.5
    return float(np.sum(raw[:n] * weight * np.cos(2 * np.pi * nu * a / m.LASER)))


def absorbance(nu, gas, empty, n):
    return -np.log10(brightness(nu, gas, n) / brightness(nu, empty, n))


def tables():
    rng = np.random.default_rng(1225)
    gas, empty = m.signal(m.light(True))[:m.ALL], m.signal(m.light(False))[:m.ALL]
    # sixteen scans of each, one after another, and their mean
    scans = [(gas + rng.normal(0, ONE, m.ALL), empty + rng.normal(0, ONE, m.ALL)) for _ in range(SCANS)]
    g = np.rint(1e6 * np.mean([s[0] for s in scans], axis=0)).astype(int)
    e = np.rint(1e6 * np.mean([s[1] for s in scans], axis=0)).astype(int)
    raw = [("point", "gas", "empty"), *zip(range(m.ALL), g.tolist(), e.tolist(), strict=True)]
    spectra = [("wavenumber", "eighth", "quarter", "half", "all")]
    spectra += [(f"{nu:.1f}", *(round(1000 * absorbance(nu, g, e, n)) for n in WAYS)) for nu in np.arange(2922.8, 2927.01, 0.2)]
    one = scans[0]
    quiet = [("wavenumber", "one", "sixteen")]
    quiet += [(nu, round(1e5 * absorbance(nu, *one, m.HALF)), round(1e5 * absorbance(nu, g, e, m.HALF))) for nu in range(2480, 2500)]
    return {"raw.csv": raw, "spectra.csv": spectra, "quiet.csv": quiet}


def main(args):
    if args not in (["--check"], ["--write"]):
        print(__doc__)
        return 2
    for name, rows in tables().items():
        if args == ["--write"]:
            write(name, rows)
        elif not same(name, rows):
            print(f"fault: extract/{name} is not what the program computes")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
