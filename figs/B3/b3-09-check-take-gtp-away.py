"""B3, Chapter 9, fig:rbs-check-gtp. Three changed machines for a check question."""

from _b3 import EDGE, cross, page, tint
from _b3_01 import lines, words
from _b3_09 import room
from chb.figlib import FULL, figure


@figure("b3-09-check-take-gtp-away", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three plans of two rooms in a row. In A the gate between them is shut. In B the way out of the second room is shut. In C the way from the second room into the chain is so fast that nobody has time to leave.")
def gtp(c):
    page(c, FULL, 2.9)
    for j, (name, rows) in enumerate((("A", ["The GTP cannot", "be cut."]), ("B", ["Nobody can leave", "room 2."]), ("C", ["From room 2 into the", "chain in no time."]))):
        x = 0.1 + 4.5 * j
        c.rounded_rect(x, 0.15, x + 4.25, 7.2, 0.12, fill=tint(EDGE, 0.97), color=tint(EDGE, 0.4), width=0.9)
        words(c, x + 0.35, 6.8, name)
        for u, t in ((0.15, "1"), (1.85, "2")):
            room(c, x + u, 3.4, 1.15, 1.9, t)
        c.arrow((x + 1.34, 4.2), (x + 1.81, 4.2), color=EDGE, width=1.5)
        c.arrow((x + 3.04, 4.2), (x + 3.6, 4.2), color=EDGE, width=5.0 if name == "C" else 1.5)
        for k in range(3):
            c.circle((x + 3.8, 4.2 + 0.28 * k), 0.13, fill=tint(EDGE, 0.5), color=EDGE, width=0.7)
        c.arrow((x + 0.72, 3.3), (x + 0.72, 2.3), color=EDGE, width=1.5, both=True)
        c.arrow((x + 2.42, 3.3), (x + 2.42, 2.3), color=EDGE, width=1.5)
        words(c, x + 1.58, 5.65, "GTP", colour="#B45309")
        if name == "A":
            cross(c, x + 1.57, 4.2, 0.24, width=2.2)
        if name == "B":
            cross(c, x + 2.42, 2.8, 0.24, width=2.2)
        lines(c, x + 2.12, 1.4, rows)
