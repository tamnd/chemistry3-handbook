"""A1, Chapter 4, fig:spc-citric-shares. The shares of the four forms of citric acid against the pH."""

import math

from _a1_04 import CIT, CITRIC, LINE, STRUT, page, shares

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

for k, pk in enumerate(CITRIC):                                  # neighbours are equal at the constant between them
    s = shares(CITRIC, pk)
    assert abs(s[k] - s[k + 1]) < 1e-12
TOP = max((shares(CITRIC, p / 1000)[1], p / 1000) for p in range(8000))
assert round(100 * TOP[0]) == 77 and round(TOP[1], 1) == 3.9
assert abs(TOP[0] - 1 / (1 + 2 * 10 ** (-(CITRIC[1] - CITRIC[0]) / 2))) < 2e-3


@figure("a1-04-citric-shares", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Four curves against the pH from 0 to 9. The whole molecule falls from 100 percent. The form with one charge has a hill of 77 percent near pH 3.9, the "
            "form with two charges one of the same height near 5.6. The last form rises to 100 percent. Neighbours cross at pH 3.13, 4.76 and 6.40.")
def curves(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 9), (0, 100), box=(1.2, 1.05, 13.1, 6.2))
    c.text((0.35, 6.75), STRUT + "share, \\%", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=range(10), yticks=(0, 25, 50, 75, 100), grid=True)
    for k in range(4):
        f.curve(lambda p, k=k: 100 * shares(CITRIC, p)[k], color=LINE[k], width=2.3)
        for p in range(1, 9):
            c.circle(f(p, 100 * shares(CITRIC, p)[k]), 0.09, n=20, fill=LINE[k], color="white", width=0.6)
    for pk in CITRIC:
        c.segment(f(pk, 0), f(pk, 103), color="muted", width=0.9, dash="dashed")
        c.text(f(pk, 107), f"{math.floor(100 * pk + 0.5) / 100:.2f}", color="mutedtext")
    for p, y, k, pos in ((1.1, 84, 0, "center"), (3.94, 84, 1, "center"), (5.58, 84, 2, "center"), (7.9, 84, 3, "center")):
        c.text(f(p, y), STRUT + CIT[k], color=LINE[k] if k else "#4F74C4", pos=pos)
    c.text((7.15, 0.25), "pH", color="mutedtext")
