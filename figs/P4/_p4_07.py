"""Shared by the figures of P4, Chapter 7: nitrogen in a room, the law of the line of centres, the seven pairs of the air, balls.

The molecule that flies is blue and its partners are grey. What has enough energy along the line of the centres is purple, what the
steric factor takes is amber, and a line of the model is green. The numbers of the text are checked here with an `assert`.
"""

import csv
import math
import os
import random

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint
from _p4_01 import CM, WATER, card, dots, frame, lines
from _p4_05 import INK, ROOT, R, area, bar, mix, tag, text

from chb.figlib import FILL, FULL, WIDE
from chb.figlib import BACK as UNDER
from chb.figlib import physics as pl

ONE, OTHER, READY, SHAPE, MODEL, WARM, COLD = USED, "#64748B", HIDDEN, FORMED, FORWARD, BACK, USED
KB, NA, AMU, ROOM = 1.380649e-23, 6.02214076e23, 1.66053906660e-27, 298.15
SMALL = "footnotesize"


def mean_speed(m, t=ROOM):
    """The mean speed (m/s) for a molar mass, or a reduced one, in g/mol."""
    return math.sqrt(8 * R * t / (math.pi * m * 1e-3))


def reduced(a, b):
    return a * b / (a + b)


def rt(t=ROOM):
    return R * t / 1e3


def share(e, t=ROOM):
    return math.exp(-e / rt(t))


# --------------------------------------------------------------------- nitrogen at 25 °C and 1 atm
D, SIGMA = 0.37, 0.43                                     # nm and nm2
SPEED = mean_speed(28.014)
CROWD = 101325 / (KB * ROOM)                              # molecules per m3
Z1 = math.sqrt(2) * SIGMA * 1e-18 * SPEED * CROWD         # meetings of one molecule per second
LAM = SPEED / Z1 * 1e9                                    # nm
EDGE = CROWD ** (-1 / 3) * 1e9                            # nm, the way to the neighbour
ALL = Z1 * CROWD / 2 * 1e-6                               # meetings per mL and second
assert (round(SPEED), f"{Z1:.1e}", round(LAM), f"{EDGE:.1f}", f"{ALL:.1e}", f"{1e9 / Z1:.2f}") == (475, "7.1e+09", 67, "3.4", "8.7e+28", "0.14")

# --------------------------------------------------------------------- the seven pairs of the lab
AIR = 0.35e-14                                            # cm2, the cross section that the chapter takes for all


class Pair:
    def __init__(self, row):
        self.name, self.a, self.b, self.k = row["pair"], float(row["A_cm3_per_s"]), float(row["B_K"]), float(row["k298_cm3_per_s"])
        self.v = mean_speed(reduced(float(row["M1_g_per_mol"]), float(row["M2_g_per_mol"])))
        self.all = AIR * self.v * 100                     # cm3/s
        self.p = self.a / (math.sqrt(math.e) * self.all)
        self.e0 = self.b * R / 1e3 - rt() / 2
        self.u = math.hypot(math.log(10) * float(row["dlog10k_298"]), float(row["dB_K"]) / 298)   # of ln A
        self.lost = (-math.log10(share(self.e0)), -math.log10(self.p))                            # powers of ten: energy, shape
        left, right = self.name.split(" + ")
        self.tex = r"\mathrm{" + "+".join("".join(f"_{ch}" if ch.isdigit() else ch for ch in s) for s in (left, right)) + "}"


with open(os.path.join(ROOT, "data", "P4", "air-factors-2004", "extract", "seven-pairs.csv"), encoding="utf-8") as _f:
    PAIRS = [Pair(r) for r in csv.DictReader(_f)]
NO_O3 = PAIRS[5]
assert [f"{p.p:.2g}" for p in PAIRS] == ["0.019", "0.0032", "0.0071", "0.007", "0.0042", "0.0041", "0.00047"]
assert [f"{math.exp(p.u):.2g}" for p in PAIRS] == ["2", "31", "2", "2", "2.9", "2", "1.7"]


# --------------------------------------------------------------------- signs
def ball(c, x, y, r, color=OTHER, k=0.62, width=0.8, dash="solid", centre=False):
    """A hard ball, with a dot at its centre if you like."""
    c.circle((x, y), r, n=60, color=color, width=width, fill=tint(color, k) if k is not None else None, dash=dash)
    if centre:
        c.point((x, y), color=color, r=1.3)


def crowd(n, box, r, seed, gap=0.02, tries=20000):
    """n places for balls of the radius r in the box (x0, y0, x1, y1), without a touch."""
    rnd, out = random.Random(seed), []
    for _ in range(tries):
        x, y = rnd.uniform(box[0] + r, box[2] - r), rnd.uniform(box[1] + r, box[3] - r)
        if all(math.hypot(x - u, y - v) > 2 * r + gap for u, v in out):
            out.append((x, y))
            if len(out) == n:
                return out
    raise ValueError("no room")


def both(c, p, q, words="", color="muted", gap=3, pos="above", **kw):
    """A line with an arrow at each end."""
    c.arrow(p, q, color=color, width=0.7)
    c.arrow(q, p, color=color, width=0.7)
    if words:
        c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), words, pos=pos, gap=gap, color=color, **kw)


def label(c, x, y, words, color="ink", pos="right", gap=0, **kw):
    """Small words at a point."""
    c.text((x, y), words, pos=pos, gap=gap, color=color, size=kw.pop("size", SMALL), **kw)


__all__ = ["AIR", "ALL", "CM", "COLD", "CROWD", "D", "EDGE", "FILL", "FULL", "GREY", "INK", "KB", "LAM", "MODEL", "NA", "NO_O3", "ONE", "OTHER", "PAIRS", "R",
           "READY", "ROOM", "SHAPE", "SIGMA", "SMALL", "SPEED", "UNDER", "WARM", "WATER", "WIDE", "Z1", "area", "ball", "bar", "both", "card", "crowd",
           "dots", "frame", "label", "lines", "math", "mean_speed", "mix", "np", "page", "pl", "random", "reduced", "rt", "share", "tag", "text", "tint"]
