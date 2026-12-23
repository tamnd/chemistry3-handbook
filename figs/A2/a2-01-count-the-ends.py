"""A2, Chapter 1, fig:clu-hooks. The hooks of the ten atoms of C3H6O, and what follows from their number."""

import math

from _a2 import WRONG, page
from _a2_01 import words
from _a2_ideas import box, link

from chb.figlib import FULL, figure

H = 2.35
HOOKS = {"C": 4, "H": 1, "O": 2}
ATOMS = ["C"] * 3 + ["O"] + ["H"] * 6
TOTAL = sum(HOOKS[a] for a in ATOMS)
assert (TOTAL, TOTAL // 2, len(ATOMS) - 1) == (20, 10, 9)


def ball(c, x, y, a):
    r = {"C": 0.34, "O": 0.34, "H": 0.24}[a]
    n = HOOKS[a]
    for k in range(n):
        t = math.radians({4: 45, 2: 0, 1: 90}[n] + 360 * k / n)
        u, v = math.cos(t), math.sin(t)
        p = (x + (r + 0.2) * u, y + (r + 0.2) * v)
        c.segment((x + r * u, y + r * v), p, color="ink", width=1.4)
        c.arc((p[0] + 0.09 * u, p[1] + 0.09 * v), 0.09, math.degrees(t) - 180, math.degrees(t) + 80, color="ink", width=1.4)
    fill = {"C": "#374151", "O": "#C30503", "H": "white"}[a]
    c.circle((x, y), r, color="ink", width=0.9, fill=fill)
    c.text((x, y), a, color="ink" if a == "H" else "white")


@figure("a2-01-count-the-ends", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Ten balls with hooks: three carbon with four hooks each, one oxygen with two, six hydrogen with one each. Below: 12 and 2 and 6 make 20 hooks, so 10 bonds. Nine bonds "
            "hold ten balls together. One bond is left for a ring or a second bond.")
def ends(c):
    page(c, FULL, H)
    for k in range(3):
        ball(c, 0.85 + 1.5 * k, 4.75, "C")
    ball(c, 5.85, 4.75, "O")
    for k in range(6):
        ball(c, 7.6 + 1.02 * k, 4.6, "H")
    words(c, 2.35, 3.55, "3 · 4 = 12", "mutedtext")
    words(c, 5.85, 3.55, "2", "mutedtext")
    words(c, 10.15, 3.55, "6 · 1 = 6", "mutedtext")
    a = box(c, 1.6, 2.1, 2.7, 0.8, "20 hooks")
    b = box(c, 6.1, 2.1, 2.7, 0.8, "10 bonds")
    d = box(c, 11.4, 2.1, 3.6, 0.8, "1 bond is left", WRONG, strong=True)
    link(c, a, b, "two in each", side=1)
    link(c, b, d, "$-\\,9$", side=1)
    words(c, 6.1, 1.2, "nine hold ten balls together", "mutedtext")
    words(c, 11.4, 1.2, "a ring or a second bond", WRONG)
    words(c, 6.7, 0.35, "$D = 10 - 9 = 1$")
