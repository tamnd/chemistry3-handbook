"""S14, Chapter 10, fig:ice-pairs-in-dna. The two pairs of letters of DNA from the measured places of their atoms."""

import csv
import math
import os

import numpy as np
from _s14 import MARK, page
from _s14_10 import ROOT, dots

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BONDS = {"C": "N1-C2 C2-O2 C2-N3 N3-C4 C4-N4 C4-C5 C5-C6 C6-N1 N1-C1'", "T": "N1-C2 C2-O2 C2-N3 N3-C4 C4-O4 C4-C5 C5-C7 C5-C6 C6-N1 N1-C1'",
         "A": "N9-C8 C8-N7 N7-C5 C5-C6 C6-N6 C6-N1 N1-C2 C2-N3 N3-C4 C4-C5 C4-N9 N9-C1'",
         "G": "N9-C8 C8-N7 N7-C5 C5-C6 C6-O6 C6-N1 N1-C2 C2-N2 C2-N3 N3-C4 C4-C5 C4-N9 N9-C1'"}
# The hydrogen atoms on nitrogen: the atom, its neighbours in the base, and how many H it holds. An X-ray does not show them.
HOLD = {"C": {"N4": 2}, "T": {"N3": 1}, "A": {"N6": 2}, "G": {"N1": 1, "N2": 2}}
# The dotted lines: from the letter and atom that give to the letter and atom that take, and the distance of the table in angstroms.
LINES = {"CG": (("C", "N4", "G", "O6", 2.69), ("G", "N1", "C", "N3", 2.82), ("G", "N2", "C", "O2", 2.77)),
         "AT": (("A", "N6", "T", "O4", 2.91), ("T", "N3", "A", "N1", 2.70))}


def read(number):
    out = {}
    with open(os.path.join(ROOT, "data", "S14", "dna-1bna", "extract", "two-pairs.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if int(r["pair"]) == number:
                out.setdefault(r["base"], {})[r["atom"]] = np.array([float(r[k]) for k in ("x_A", "y_A", "z_A")])
    return out


def lay(two, left):
    """The pair on the page: seen at right angles to its best plane, with the base `left` on the left and its strand below."""
    p = np.concatenate([list(b.values()) for b in two.values()])
    mid = p.mean(axis=0)
    axes = np.linalg.svd(p - mid)[2]
    see = {k: {n: (q - mid) @ axes[:2].T for n, q in b.items()} for k, b in two.items()}
    other = next(k for k in two if k != left)
    a, b = see[left]["C1'"], see[other]["C1'"]
    t = math.atan2(*(b - a)[::-1])
    turn = np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
    see = {k: {n: turn @ q for n, q in v.items()} for k, v in see.items()}
    foot = (see[left]["C1'"][1] + see[other]["C1'"][1]) / 2
    if np.mean([q[1] for v in see.values() for q in v.values()]) < foot:                  # turn the sheet over
        see = {k: {n: q * (1, -1) for n, q in v.items()} for k, v in see.items()}
    return see


@figure("s14-10-pairs-in-dna", size=(FULL, 2.5), kind="molecule-3d",
        alt="Two pairs of flat molecules made of rings. A and T are joined by two dotted lines, G and C by three. Each dotted line starts at an H on N and ends at O or N. At the lower "
            "ends lines go to the two strands.")
def pairs(c):
    page(c, FULL, 2.5)
    k = 0.565
    for number, left, right, x in ((5, "A", "T", 3.2), (3, "G", "C", 10.15)):
        two = read(number)
        lines = LINES["AT" if left == "A" else "CG"]
        for g, n, t, m, d in lines:
            assert abs(float(np.linalg.norm(two[g][n] - two[t][m])) - d) < 0.006
        see = lay(two, left)
        every = np.array([q for v in see.values() for q in v.values()])
        mid = (every.min(axis=0) + every.max(axis=0)) / 2
        put = lambda q, mid=mid, x=x: np.array([x, 3.4]) + k * (q - mid)  # noqa: E731
        at = {(b, n): put(q) for b, v in see.items() for n, q in v.items()}
        aims = {(g, n): (t, m) for g, n, t, m, _ in lines}
        for b in (left, right):
            joined = {}
            for bond in BONDS[b].split():
                p, q = bond.split("-")
                joined.setdefault(p, []).append(q)
                joined.setdefault(q, []).append(p)
                c.segment(at[b, p], at[b, q], width=1.8)
            for n, count in HOLD[b].items():
                here = at[b, n]
                back = np.mean([at[b, j] for j in joined[n]], axis=0) - here
                a0 = math.degrees(math.atan2(*(-back)[::-1]))
                ways = [a0] if count == 1 else [a0 - 60, a0 + 60]
                for a in ways:
                    h = here + k * 1.01 * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
                    c.segment(here, h, width=1.4)
                    at[b, n, round(a)] = h
                    ch.atom(c, h, "H", r=0.13, show="none")
        for g, n, t, m, _ in lines:
            hs = [q for key, q in at.items() if len(key) == 3 and key[:2] == (g, n)]
            h = min(hs, key=lambda q: float(np.linalg.norm(q - at[t, m])))
            dots(c, h, at[t, m], 0.13, 0.18, r=0.045, gap=0.15)
        for key, q in at.items():
            if len(key) == 2 and key[1] != "C1'":
                ch.atom(c, q, key[1][0], r=0.18, show="symbol", size="tiny")
        for b in (left, right):
            q = at[b, "C1'"]
            c.text((q[0], q[1] - 0.3), "strand", size="footnotesize")
            m = np.mean([p for key, p in at.items() if key[0] == b and len(key) == 2], axis=0)
            c.text((m[0], 5.9), b)
        c.text((x, 0.45), f"{len(lines)} dotted lines", size="small", color=MARK)
        assert len(aims) == len(lines) == (2 if left == "A" else 3)
