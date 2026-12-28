"""T6, Chapter 13, section 2. A bed that dies from the entrance."""

from _t6 import GREY, TUBE, WRONG, curve, mark, page, plot, rect, says, words
from _t6_13 import bed, left, turned

from chb.figlib import BACK, FULL, figure

H = 3.35


@figure("t6-13-poison-front", size=(FULL, H), kind="graph",
        alt="Above, the same bed on days 0, 100, 200 and 300. The dead pale part grows from the entrance: none, a quarter, a half, three quarters. Below, the conversion falls slowly at first and then ever faster: 0.950, 0.895, 0.777, 0.528, and zero on day 400. A dashed line shows a bed that fades everywhere.")
def draw(c):
    page(c, FULL, H)
    for k in range(4):
        x0 = 0.35 + 3.3 * k
        rect(c, x0, 6.55, x0 + 2.55, 7.5, colour=TUBE, width=1.6, fill="#ffffff", layer=BACK)
        bed(c, x0 + 0.05, 6.6, x0 + 2.5, 7.45, lambda s, k=k: 1.0 if s > k / 4 else 0.0, r=0.14)
        c.arrow((x0 - 0.3, 7.02), (x0 - 0.02, 7.02), color="ink", width=1.2)
        words(c, x0 + 1.27, 7.95, f"day {100 * k}")
        if k:
            c.segment((x0 + 2.55 * k / 4, 6.4), (x0 + 2.55 * k / 4, 7.65), color=WRONG, width=1.8)
    at = plot(c, (1.4, 1.3, 10.3, 5.3), (0, 400), (0, 1), (0, 100, 200, 300, 400), (0, 0.25, 0.5, 0.75, 1), "day", "conversion", grid=True)
    curve(c, at, lambda t: turned(3 * (1 - t / 400)), 0, 400, colour=TUBE, width=2.4)
    curve(c, at, lambda t: turned(3 * left(t)), 0, 400, colour=GREY, width=1.4, dash="dashed")
    for t in (0, 100, 200, 300, 400):
        mark(c, *at(t, turned(3 * (1 - t / 400))), TUBE)
    words(c, 10.45, 2.75, ["orange: a front", "that moves"], pos="right")
    words(c, 10.45, 1.75, ["dashed: a bed that", "fades everywhere"], pos="right", colour="mutedtext")
    says(c, 13.35, 0.2, "model, computed")
