"""B1, Chapter 11, fig:lip-atoms. Twelve phospholipids of a computed sheet as balls and sticks, and the same piece as a cartoon."""

import math

import numpy as np
from _b1 import page
from _b1_11 import GREY, TAIL, heading, rows, say, sheet, tint, upright
from chb.figlib import FULL, elements, figure

H = 2.95
CM_NM = 1.12


@figure("b1-11-bilayer-in-atoms", size=(FULL, H), kind="molecule-3d",
        alt="Left: twelve phospholipids as balls and sticks. The oxygen, nitrogen and phosphorus atoms of the heads lie at the top and at the bottom at different heights. Between them the ochre tails run in many directions, and none is straight. Right: the same piece as a cartoon with six even signs in each of two rows, 4 nanometres from head to head.")
def f(c):
    page(c, FULL, H)
    heading(c, 3.9, 7.1, "as computed, with its atoms")
    heading(c, 10.7, 7.1, "as a cartoon")
    data = rows("B1/lipid-sheet/extract/twelve.csv")
    q = np.array([[float(r[k]) for k in ("x_nm", "y_nm", "z_nm")] for r in data])
    q -= (q.max(0) + q.min(0)) / 2
    t, u = math.radians(28), math.radians(6)
    x = math.cos(t) * q[:, 0] - math.sin(t) * q[:, 1]
    d = math.sin(t) * q[:, 0] + math.cos(t) * q[:, 1]       # the depth, larger is farther away
    y = math.cos(u) * q[:, 2] - math.sin(u) * d
    d = math.cos(u) * d + math.sin(u) * q[:, 2]
    at = np.column_stack([3.9 + CM_NM * x, 3.7 + CM_NM * y])
    kind = [r["atom"][0] for r in data]
    fade = lambda k: 0.45 * (d[k] - d.min()) / (d.max() - d.min())
    ink = lambda k: tint(TAIL if kind[k] == "C" else elements.colour(kind[k]), fade(k))
    who = [(r["layer"], r["molecule"]) for r in data]
    parts = [(d[k], "ball", k, k) for k in range(len(q))]
    for i in range(len(q)):
        for j in range(i + 1, min(i + 52, len(q))):
            if who[i] == who[j] and np.linalg.norm(q[i] - q[j]) < 0.185:
                parts.append(((d[i] + d[j]) / 2 + 0.01, "bond", i, j))
    for _, what, i, j in sorted(parts, reverse=True):
        if what == "bond":
            c.segment(at[i], at[j], color=ink(i), width=1.5)
        else:
            c.circle(at[i], 0.052 if kind[i] == "C" else 0.085, color=None, fill=ink(i))
    sheet(c, 9.1, 12.3, 3.7, half=1.95 * CM_NM, step=0.64, r=0.27, soft=0.03, jitter=0, width=1.6, gap=0.26)
    upright(c, 8.35, 3.7 - 1.95 * CM_NM, 3.9 * CM_NM, "", "left")
    say(c, 8.2, 3.7, "4 nm", "ink", "left")
    say(c, 3.9, 0.35, "one moment of the film", GREY)
    say(c, 10.7, 0.35, "good for counting", GREY)
