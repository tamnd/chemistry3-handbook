"""P10, Chapter 7, section 3. Pieces of wood from different times share their summers."""

import random

from _p10_07 import INK, LINE, page, rect, says, words

from chb.figlib import BACK, FULL, figure

H = 3.05
COLOURS = "real"
_rng = random.Random(77)
YEARS = 96
SUMMER = [_rng.choice([0.045, 0.06, 0.1, 0.115, 0.13, 0.15, 0.165]) for _ in range(YEARS)]
X0, X1 = 3.3, 13.0
_scale = (X1 - X0) / sum(SUMMER)
EDGE = [X0 + _scale * sum(SUMMER[:k]) for k in range(YEARS + 1)]      # the outer end of each ring
PIECES = (("a living tree", 66, 96, True), ("a beam of a house", 43, 77, False), ("a beam of a bridge", 21, 54, False), ("a trunk from a river bed", 0, 32, False))
assert all(PIECES[k][1] < PIECES[k + 1][2] - 8 for k in range(3))


@figure("p10-07-rings-tell-the-year", size=(FULL, H), kind="drawing",
        alt="Four strips of wood under each other: a living tree on the right, a beam of a house, a beam of a bridge, and a trunk from a river bed on the left. Each strip shares some eleven rings with the next one, with the same row of thin and thick rings. Pale bands mark the shared rings.")
def draw(c):
    page(c, FULL, H)
    for k, (what, a, b, bark) in enumerate(PIECES):
        y = 5.8 - 1.25 * k
        rect(c, EDGE[a], y, EDGE[b], y + 0.8, colour="#5B3A1E", width=0.9, fill="#EBD6B3")
        for j in range(a + 1, b):
            c.segment((EDGE[j], y), (EDGE[j], y + 0.8), color="#8A5A2B", width=1.0)
        if bark:
            c.segment((EDGE[b], y), (EDGE[b], y + 0.8), color=INK, width=3.4)
        words(c, EDGE[a] - 0.2 if k < 3 else EDGE[b] + 0.25, y + 0.4, what, pos="left" if k < 3 else "right")
        if k < 3:
            c0, c1 = EDGE[a], EDGE[PIECES[k + 1][2]]
            rect(c, c0, y - 0.45, c1, y, colour=None, width=0, fill="#C9DDF0", layer=BACK)
    c.arrow((X1, 1.3), (X0, 1.3), color=LINE, width=1.4)
    words(c, X1 + 0.2, 0.85, "today", pos="left")
    words(c, X0, 0.85, "earlier", pos="right")
    words(c, (X0 + X1) / 2, 0.85, "pale blue: rings that two pieces share", colour="mutedtext")
    says(c, 13.35, 0.2, "invented rings")
