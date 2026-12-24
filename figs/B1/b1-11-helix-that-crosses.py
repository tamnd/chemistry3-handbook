"""B1, Chapter 11, fig:lip-helix. A helix of twenty oily residues across the sheet, and its sequence as badges."""

import math

import numpy as np
from _b1 import OILY, page
from _b1 import POLAR as WET
from _b1 import badge
from _b1_11 import GREY, SEA, TAIL, say, sheet, tint, upright
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.35
Y, OILHALF = 5.0, 1.5                                       # one nanometre is one centimetre
ENDS = (("polar", "plus", "polar", "plus"), ("minus", "polar", "plus", "polar"))


@figure("b1-11-helix-that-crosses", size=(FULL, H), kind="drawing",
        alt="A sheet from the side with 3 nanometres of oil. An α helix stands upright in it. Its part in the oil is ochre, and its ends in the water are green. Below, the sequence as a row of 28 badges: four for water, twenty oily ones with a drop, four for water. A bracket over the twenty says 20 times 0.15 nanometres are 3 nanometres.")
def f(c):
    page(c, FULL, H)
    c.polygon([(0.1, 2.05), (13.36, 2.05), (13.36, 8.35), (0.1, 8.35)], color=None, fill=SEA, layer=FILL)
    h = 0.2
    c.polygon([(0.1, Y - OILHALF - h), (13.36, Y - OILHALF - h), (13.36, Y + OILHALF + h), (0.1, Y + OILHALF + h)], color=None, fill=tint(TAIL, 0.88))
    mid = 6.7
    sheet(c, 0.4, 5.75, Y, half=OILHALF + h, step=0.5, r=h, soft=0.06, seed=2)
    sheet(c, 7.65, 13.05, Y, half=OILHALF + h, step=0.5, r=h, soft=0.06, seed=3)
    lo, hi = Y - OILHALF - 0.6, Y + OILHALF + 0.6
    z = np.linspace(lo, hi, 700)
    a = 2 * math.pi * (z - lo) / 0.54
    x, front = mid + 0.42 * np.cos(a), np.sin(a) > 0
    ink = lambda v: OILY if abs(v - Y) < OILHALF else WET
    c.rounded_rect(mid - 0.62, lo - 0.1, mid + 0.62, hi + 0.1, 0.25, color=None, fill="white")
    for want, width, k in ((False, 2.0, 0.55), (True, 4.0, 0.0)):
        start = 0
        for i in range(1, len(z) + 1):
            if i == len(z) or front[i] != front[start] or ink(z[i]) != ink(z[start]):
                if front[start] == want and i - start > 1:
                    s = slice(max(start - 1, 0), min(i + 1, len(z)))
                    c.path(np.column_stack([x[s], z[s]]), color=tint(ink(z[start]), k) if k else ink(z[start]), width=width)
                start = i
    upright(c, 5.98, Y - OILHALF, 2 * OILHALF, "", "left")
    c.rounded_rect(3.55, Y - 0.28, 5.8, Y + 0.28, 0.1, color=None, fill="white")
    say(c, 5.75, Y, "3 nm of oil", "ink", "left")
    say(c, 0.9, 7.95, "water", GREY)
    say(c, 0.9, 2.45, "water", GREY)
    kinds = [*ENDS[0], *["oily"] * 20, *ENDS[1]]
    step, x0 = 0.465, 6.73 - 13.5 * 0.465
    c.segment((x0, 0.45), (x0 + 27 * step, 0.45), color=GREY, width=1.2)
    for k, kind in enumerate(kinds):
        badge(c, kind, x0 + k * step, 0.45, 0.2)
    u, v = x0 + 4 * step - 0.2, x0 + 23 * step + 0.2
    c.path([(u, 0.85), (u, 0.97), (v, 0.97), (v, 0.85)], color=OILY, width=1.0)
    say(c, (u + v) / 2, 1.4, r"20 residues $\times$ 0.15 nm = 3.0 nm", OILY)
