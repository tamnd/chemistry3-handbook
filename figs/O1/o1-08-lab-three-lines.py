"""O1, Chapter 8, fig:sub-lab-three-lines. Three sets of rate constants against the amount of the partner, and the corner of the third one."""

import os

import numpy as np
from _o1_08 import CENTRE, IN, OUT, page, table, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A = [(0.102, 2.79), (0.106, 2.90), (0.182, 4.67)]
B = [(float(r["hydroxide_mol_per_l"]), float(r["k_1e-7_per_s"])) for r in table("hydroxide-1946", "hydroxide")]
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "O1", "two-streams-simulated", "extract", "rates.csv")
C = [tuple(p) for p in np.loadtxt(FILE, delimiter=",", skiprows=2)]          # the first line says that the numbers are simulated
UP, START = np.polyfit(*zip(*C, strict=True), 1, w=[1 / k for _, k in C])          # each point is off by a part of its own size
ZERO = sum(b * k for b, k in A) / sum(b * b for b, _ in A)
assert round(UP, 2) == 4.62 and round(START, 3) == 0.247 and all(abs(ZERO * b / k - 1) < 0.045 for b, k in A)


@figure("o1-08-lab-three-lines", size=(FULL, 3.6), kind="graph",
        alt="Four graphs of a rate constant against the amount of the partner. A: three points on a line that starts at zero and rises. B: three points on a level line at 1.54. "
            "C: six points on a rising line that seems to start at zero. The corner of C up to 0.1 mol/L: four points on a rising line that starts at 0.25.")
def three_lines(c):
    page(c, FULL, 3.6)
    for x, y, name, pts, wide, xs, top, ys, line, colour, unit in (
            (1.0, 5.75, "A, measured", A, 0.2, (0.1, 0.2), 6, (2, 4, 6), (0, ZERO), IN, "$10^{-4}$ 1/s"),
            (8.0, 5.75, "B, measured", B, 0.2, (0.1, 0.2), 2, (1, 2), (1.54, 0), CENTRE, "$10^{-7}$ 1/s"),
            (1.0, 1.05, "C, simulated", C, 1, (0.5, 1), 6, (2, 4, 6), (START, UP), OUT, "$10^{-5}$ 1/s"),
            (8.0, 1.05, "the corner of C", C[:4], 0.1, (0.05, 0.1), 0.8, (0.2, 0.4, 0.6, 0.8), (START, UP), OUT, "$10^{-5}$ 1/s")):
        f = ph.Frame(c, (0, wide), (0, top), box=(x, y, x + 4.7, y + 2.3))
        for v in ys:
            c.segment(f(0, v), f(wide, v), color="light", width=0.6)
            c.text((x - 0.12, f(0, v)[1]), "$%g$" % v, pos="left", gap=0)
        for v in (0, *xs):
            c.segment(f(v, 0), f(v, 0) + [0, -0.08], color="ink", width=0.8)
            c.text(f(v, 0) + np.array([0, -0.34]), "$%g$" % v)
        c.path([(x, y + 2.45), (x, y), (x + 4.85, y)], color="ink", width=0.8)
        c.segment(f(0, line[0]), f(wide, line[0] + line[1] * wide), color=colour, width=1.1)
        for p in pts:
            c.circle(f(*p), 0.1, fill=colour, color="white", width=0.5)
        words(c, x, y + 2.75, name, colour, "right")
        words(c, x + 4.7, y + 2.75, "in " + unit, "mutedtext", "left")
        words(c, x + 2.35, y - 0.75, "partner in mol/L", "mutedtext")
    x, y = 8.0, 1.05
    words(c, x + 0.35, y + 0.35, "starts at 0.25", OUT, "right")
