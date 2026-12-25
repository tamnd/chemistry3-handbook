"""Compute the raw signal of hydrogen chloride of P5, Chapter 12, and the spectra that come out of it.

Run it from anywhere: python data/P5/hcl-raw-signal/make.py. The light, the lines and the signal are those of figs/P5/_p5_12.py.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "figs" / "P5"))

import _p5_12 as m  # noqa: E402

ONE = 20e-6             # the noise of one scan for each reading, as a part of the spike
SCANS = 16
WAYS = (m.EIGHTH, 2 * m.EIGHTH, m.HALF, m.ALL)


def write(name, head, rows):
    with open(HERE / "extract" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def brightness(nu, raw, n):
    """The way back at one wavenumber, as the lab does it: each reading times its weight times the trial wave."""
    a = np.arange(n)
    weight = 0.5 + 0.5 * np.cos(np.pi * a / n)
    weight[0] = 0.5
    return float(np.sum(raw[:n] * weight * np.cos(2 * np.pi * nu * a / m.LASER)))


def absorbance(nu, gas, empty, n):
    return -np.log10(brightness(nu, gas, n) / brightness(nu, empty, n))


def main():
    rng = np.random.default_rng(1225)
    gas, empty = m.signal(m.light(True))[:m.ALL], m.signal(m.light(False))[:m.ALL]
    # sixteen scans of each, one after another, and their mean
    scans = [(gas + rng.normal(0, ONE, m.ALL), empty + rng.normal(0, ONE, m.ALL)) for _ in range(SCANS)]
    g = np.rint(1e6 * np.mean([s[0] for s in scans], axis=0)).astype(int)
    e = np.rint(1e6 * np.mean([s[1] for s in scans], axis=0)).astype(int)
    write("raw.csv", ("point", "gas", "empty"), zip(range(m.ALL), g.tolist(), e.tolist(), strict=True))
    write("spectra.csv", ("wavenumber", "eighth", "quarter", "half", "all"),
          [(f"{nu:.1f}", *(round(1000 * absorbance(nu, g, e, n)) for n in WAYS)) for nu in np.arange(2922.8, 2927.01, 0.2)])
    one = scans[0]
    write("quiet.csv", ("wavenumber", "one", "sixteen"),
          [(nu, round(1e5 * absorbance(nu, *one, m.HALF)), round(1e5 * absorbance(nu, g, e, m.HALF))) for nu in range(2480, 2500)])


if __name__ == "__main__":
    main()
