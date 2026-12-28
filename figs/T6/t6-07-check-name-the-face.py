"""T6, Chapter 7, section 4, check question. Four records without names."""

from _t6 import REAL, curve, page, plot, says, words
from _t6_07 import FULL, figure, layer_e, tanks_e

H = 2.2


@figure("t6-07-check-name-the-face", size=(FULL, H), kind="graph",
        alt="Four curves E of t without names, all with a mark at one space time. P is a narrow hill round the mark. Q falls from the start. R stays at zero up to half of the mark, jumps up and falls with a tail. S climbs from zero to a low wide hill before the mark.")
def way(c):
    page(c, FULL, H)
    for k, (name, f, a, top) in enumerate((("P", lambda x: tanks_e(30, x), 0, 2.4), ("Q", lambda x: tanks_e(1, x), 0, 1.15), ("R", layer_e, 0.5, 4.4), ("S", lambda x: tanks_e(2, x), 0, 0.95))):
        x0 = 0.4 + 3.36 * k
        at = plot(c, (x0, 1.4, x0 + 2.6, 4.4), (0, 3), (0, top), (1,), (), tick=lambda v: "1")
        if a:
            c.path([at(0, 0), at(a, 0), at(a, f(a))], color=REAL, width=2.0)
        curve(c, at, f, a, 2.95, colour=REAL, width=2.0, n=200)
        words(c, x0 + 1.9, 4.5, name)
    says(c, 13.3, 0.3, "computed, time in units of the space time")
