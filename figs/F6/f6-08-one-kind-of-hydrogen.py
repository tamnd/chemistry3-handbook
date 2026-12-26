"""F6, Chapter 8, fig:smo-one-kind. One mark on a closed ring of six places, and one mark on an open chain."""

from _f6_08 import FULL, GREY, SOURCE, arrow, canvas, figure, mark, polar, ring, say

CHAIN = {min(k, 5 - k) for k in range(6)}
assert len(CHAIN) == 3


@figure("f6-08-one-kind-of-hydrogen", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Above, three rings of six places with one mark, each at another place, with an arrow that turns the mark to the top, and then one ring with the mark at the top: one kind. Below, three open chains of six places. The mark is at the end, next to the end, or in the middle: three kinds.")
def one_kind(c):
    canvas(c, FULL, 2.3)
    y = 4.6
    for i, k in enumerate((1, 2, 4)):
        x = 1.05 + 2.55 * i
        ring(c, x, y, 0.62, {k: "B"})
        a0, a1 = 60 * k, 0 if k < 4 else 360
        pts = [(x + polar(a0 + (a1 - a0) * t, 0.98)[0], y + polar(a0 + (a1 - a0) * t, 0.98)[1]) for t in [0.12 + 0.76 * s / 20 for s in range(21)]]
        c.path(pts, color=SOURCE, width=1.1, arrow="->")
    arrow(c, (7.6, y), (8.5, y), GREY)
    ring(c, 9.55, y, 0.62, {0: "B"})
    say(c, 10.75, y, "closed ring: 1 kind", pos="right", color=SOURCE)
    for i, (k, words) in enumerate(((0, "at the end"), (1, "next to the end"), (2, "in the middle"))):
        x0 = 0.35 + 3.45 * i
        p = [(x0 + 0.5 * j, 1.75 + (0.17 if j % 2 else -0.17)) for j in range(6)]
        c.path(p, color="ink", width=1.4)
        for j, q in enumerate(p):
            if j == k:
                mark(c, *q, "B", 0.17)
            else:
                c.circle(q, 0.05, n=16, color="ink", fill="white", width=0.8)
        say(c, x0 + 1.25, 0.95, words)
    say(c, 10.75, 1.75, "open chain: 3 kinds", pos="right", color=SOURCE)
    c.segment((0.1, 3.0), (13.35, 3.0), color="#D8DDE3", width=0.6)
