"""T6, Chapter 1, section 4, check question. Three small curves without numbers."""

from _t6 import REAL, page, panel, words
from _t6_01 import FULL, figure

H = 2.0


@figure("t6-01-check-equal-areas", size=(FULL, H), kind="graph",
        alt="Three small graphs of one over the rate against the conversion. In P the curve rises. In Q it is level. In R it falls.")
def way(c):
    page(c, FULL, H)
    shapes = (("P", lambda x: 0.22 / (1 - 0.78 * x)), ("Q", lambda x: 0.5), ("R", lambda x: 0.95 - 0.7 * x))
    for k, (name, f) in enumerate(shapes):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.1, x0 + 4.35, 4.95, name)
        a, b, w, h = x0 + 0.95, 1.0, 2.8, 2.8
        c.path([(a, b), (a + w + 0.25, b)], arrow="->", width=1.0)
        c.path([(a, b), (a, b + h + 0.25)], arrow="->", width=1.0)
        c.path([(a + w * i / 40, b + h * f(i / 40)) for i in range(41)], color=REAL, width=2.4)
        words(c, a + w / 2, 0.55, "conversion", colour="mutedtext")
        words(c, a - 0.42, b + h - 0.1, r"$1/r$", colour="mutedtext")
