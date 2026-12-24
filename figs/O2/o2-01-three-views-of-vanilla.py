"""O2, Chapter 1, fig:mov-three-views. One breath of vanilla: the bean, the molecules in the air, and one skeleton."""

import math
import random

import numpy as np
from _o2 import page, tint
from _o2_01 import box, middle, say

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import Canvas

H = 2.35
DARK = "#4A2A14"
N2, O2 = "#1D4ED8", "#BE123C"


@figure("o2-01-three-views-of-vanilla", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three fields. What you see: a dark bean of vanilla. What the molecules do: two small skeletons of vanillin fly between many pairs of balls, the nitrogen and "
            "the oxygen of the air. What we write: the skeleton of vanillin with a shaded box round the C=O group.")
def views(c):
    page(c, FULL, H)
    vanillin = molecules.structure("structures/vanillin.yaml")
    for k, words in enumerate(("What you see", "What the molecules do", "What we write")):
        x = 0.05 + 4.5 * k
        c.rounded_rect(x, 0.65, x + 4.35, 5.85, 0.15, color="light", width=0.8, fill="white")
        say(c, x + 2.17, 0.3, words)
    t = np.linspace(-1.75, 1.75, 50)
    mid = [(2.2 + 0.95 * v, 3.2 + 0.32 * v + 0.22 * math.sin(1.4 * v)) for v in t]
    c.path(mid, color=DARK, width=11.0)
    c.circle(mid[0], 0.19, color=None, fill=DARK)
    c.path(mid[2:-2], color=tint(DARK, 0.4), width=0.9)
    a = np.array(mid[-1])
    c.path([a, a + (0.16, 0.2), a + (0.1, 0.42)], color=DARK, width=3.0)
    rnd = random.Random(7)
    taken = [(5.85, 4.55, 0.95), (7.75, 1.95, 0.95)]
    big = list(taken)
    while len(taken) < 24:
        x, y = rnd.uniform(4.85, 8.6), rnd.uniform(0.95, 5.55)
        if all(math.hypot(x - a, y - b) > r + 0.27 for a, b, r in taken):
            taken.append((x, y, 0.27))
    for k, (x, y, _) in enumerate(taken[2:]):
        a = rnd.uniform(0, math.pi)
        ink = O2 if k % 5 == 0 else N2
        u = 0.1 * np.array([math.cos(a), math.sin(a)])
        for s in (1, -1):
            c.circle((x + s * u[0], y + s * u[1]), 0.12, color=ink, width=0.6, fill=tint(ink, 0.6))
    for x, y, _ in big:
        middle(c, vanillin, x, y, 0.36)
    d = middle(Canvas(), vanillin, 11.2, 3.2, 0.84)
    box(c, d.atom(6), d.atom(7), 0.33)
    middle(c, vanillin, 11.2, 3.2, 0.84)
    say(c, 11.2, 0.98, "vanillin", "mutedtext")
