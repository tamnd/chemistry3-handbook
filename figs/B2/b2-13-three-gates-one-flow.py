"""B2, Chapter 13, three gates one flow."""

from _b2_13 import GATE, balls, page, wall, words

from chb.figlib import FULL, figure

H = 2.2


@figure("b2-13-three-gates-one-flow", size=(FULL, H), kind="drawing",
        alt="A channel seen from above with three walls. The first wall has a narrow gap and a crowd of 36 balls in front of it. The other two walls have wide gaps with 12 and 6 balls in front of them. Over each gap an arrow says 10 a minute.")
def f(c):
    page(c, FULL, H)
    y0, y1, w = 1.0, 4.0, 3.15
    for y in (y0, y1):
        c.segment((0.3, y), (0.3 + 4 * w, y), color="ink", width=1.4)
    for k, n in enumerate((36, 12, 6, 2)):
        balls(c, 0.4 + k * w, y0 + 0.1, 0.3 + (k + 1) * w - 0.1, y1 - 0.1, n, 7 + k)
    for k, (gap, name) in enumerate(((0.45, "narrow"), (1.8, "wide"), (1.8, "wide"))):
        x = 0.3 + (k + 1) * w
        wall(c, x, y0, y1, gap)
        c.arrow((x - 0.6, 4.4), (x + 0.6, 4.4), color=GATE, width=2.0)
        words(c, x, 4.85, "10 a minute")
        words(c, x, 0.55, f"gate {k + 1}, {name}")
