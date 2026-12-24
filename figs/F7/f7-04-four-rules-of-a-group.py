"""F7, Chapter 4, fig:mtb-four-rules. The four sentences about a group, one small picture for each."""

from _f7 import MIRROR, RIGHT, SAME, TURN, around, page
from _f7_04 import SIX, TEX, card, colour, polar

from chb.figlib import FULL, figure


@figure("f7-04-four-rules-of-a-group", size=(FULL, 2.15), kind="drawing",
        alt="Four panels. Closed: the six signs of ammonia in a ring, and two arrows from C 3 and sigma 1 to sigma 3 stay inside. Does nothing: a triangle with a grey round arrow. Way back: a triangle with a blue arrow against the clock and a second one with the clock. Brackets: three moves in a row, once with the first two in a frame and once with the last two in a frame.")
def rules(c):
    page(c, FULL, 2.15)
    for k, word in enumerate(("closed", "does nothing", "way back", "brackets")):
        x = 1.68 + 3.365 * k
        c.text((x, 0.45), word, tick=True)
        if k:
            c.segment((x - 1.68, 0.3), (x - 1.68, 5.2), color="light", width=0.7)
    at = (1.68, 3.0)
    c.circle(at, 1.55, color="muted", width=0.9, fill="#F8FAFC")
    spots = {n: polar(1.1, 90 - 60 * k, at) for k, n in enumerate(SIX)}
    for n, p in spots.items():
        c.label(p, TEX[n], pos="center", color=colour(n))
    for n in ("C3", "s1"):
        a, b = spots[n], spots["s3"]
        c.arrow((a[0] + 0.24 * (b[0] - a[0]), a[1] + 0.24 * (b[1] - a[1])), (b[0] + 0.24 * (a[0] - b[0]), b[1] + 0.24 * (a[1] - b[1])), color=RIGHT, width=1.1)
    card(c, (5.05, 3.0), "abc", 1.05)
    around(c, (5.05, 3.0), 1.4, 100, 340, SAME)
    card(c, (8.4, 3.0), "abc", 1.0)
    around(c, (8.4, 3.0), 1.2, 15, 100, TURN)
    around(c, (8.4, 3.0), 1.5, 115, -100, TURN)
    for y, frame in ((3.95, (0, 1)), (2.05, (1, 2))):
        xs = [10.75, 11.75, 12.75]
        for x, n, col in zip(xs, ("P", "Q", "R"), (MIRROR, SAME, TURN), strict=True):
            c.label((x, y), n, pos="center", color=col, size="large")
        a, b = xs[frame[0]] - 0.42, xs[frame[1]] + 0.42
        c.path([(a, y - 0.45), (b, y - 0.45), (b, y + 0.45), (a, y + 0.45)], closed=True, color="ink", width=1.1)
    c.label((11.75, 3.0), "=", pos="center", size="large")
