"""T6, Chapter 5, fig:hys-lab-table-of-steps. The roads P, Q and R of the second lab, step by step."""

from _t6 import GREY, MADE, REMOVED, mark, page, plot, ring, says, words
from _t6_05 import same, speed, tag

from chb.figlib import FULL, figure

def steps(t, x, n=30):
    out = [(t, x)]
    for _ in range(n):
        p = 20 * speed(t) / (1 + 20 * speed(t))
        t, x = 0.8 * t + 60, 0.8 * x
        d = p * (1 - x)
        t, x = t + 120 * d, x + d
        out.append((t, x))
    return out


WAYS = {"P": (steps(330, 0), REMOVED), "Q": (steps(340, 0), MADE), "R": (steps(350, 0.8), REMOVED)}
for name, k, t, x in (("P", 5, 319, 0.08), ("Q", 6, 367, 0.47), ("Q", 8, 409, 0.85), ("R", 10, 329, 0.28), ("R", 30, 302, 0.02)):
    same(WAYS[name][0][k][0], t, 0)
    same(WAYS[name][0][k][1], x, 2)


@figure("t6-05-lab-table-of-steps", size=(FULL, 3.3), kind="graph",
        alt="The map of temperature and conversion with the slanted line. The road P starts at a ring at 330 kelvins and 0 and goes "
            "left to 302 kelvins. Q starts at 340 and 0 and climbs with wide steps to 419 kelvins and 0.99. R starts at 350 and "
            "0.80 and runs down to the left to 302 kelvins.")
def views(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.6, 1.4, 9.9, 7.0), (300, 440), (0, 1), (300, 320, 340, 360, 380, 400, 420, 440), (0, 0.2, 0.4, 0.6, 0.8, 1), "temperature of the tank, K", "conversion", grid=True)
    c.segment(at(300, 0), at(420, 1), color=GREY, width=1.0)
    for name, (pts, ink) in WAYS.items():
        q = [at(*p) for p in pts]
        c.path(q, color=ink, width=1.2)
        for p in q[1:]:
            mark(c, *p, ink, r=0.055)
        ring(c, *q[0], ink, r=0.12)
    tag(c, at(330, 0), "P", dx=0.22, dy=0.28, colour=REMOVED)
    tag(c, at(340, 0), "Q", dx=0.3, dy=0.25, colour=MADE)
    tag(c, at(350, 0.8), "R", dx=0.3, dy=0.1, colour=REMOVED)
    words(c, 10.2, 5.4, ["Q ends hot."], pos="right", colour=MADE)
    words(c, 10.2, 4.0, ["P and R", "end cold."], pos="right", colour=REMOVED)
    says(c, 13.2, 0.35, "computed, an invented tank")
