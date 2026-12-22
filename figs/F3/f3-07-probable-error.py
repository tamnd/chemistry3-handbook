"""F3, Chapter 7, fig:rep-probable-error. The bell with the width that holds half of its area and the one that holds 68 percent."""

from _f3_07 import MEAN, SPREAD, bell, inside, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

P = 0.6745
assert abs(inside(P) - inside(-P) - 0.5) < 1e-4 and round(inside(1) - inside(-1), 2) == 0.68


@figure("f3-07-probable-error", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A bell over an axis in standard deviations. The middle part from minus 0.67 to 0.67 is coloured and carries the words half of the "
            "area. Below the curve are two bars: the short one is one probable error on each side, the longer one a standard deviation.")
def probable_error(c):
    f = ph.Frame(c, (-3.2, 5.0), (-0.16, 0.44))
    xs = [-3.2 + 0.04 * i for i in range(161)]
    mid = [-P + 2 * P * i / 40 for i in range(41)]
    c.polygon([f(-P, 0)] + [f(x, bell(x)) for x in mid] + [f(P, 0)], fill=tint(MEAN, 0.7), color=tint(MEAN, 0.7), width=0.3)
    c.path([f(x, bell(x)) for x in xs], color="ink", width=1.2)
    c.segment(tuple(f(-3.2, 0)), tuple(f(3.2, 0)), color="ink", width=0.7)
    c.text(f(0, 0.17), "half", pos="center")
    for y, w, colour, words in ((-0.05, P, MEAN, "probable error: 50 of 100"), (-0.12, 1, SPREAD, "standard deviation: 68 of 100")):
        c.segment(tuple(f(-w, y)), tuple(f(w, y)), color=colour, width=2.4)
        c.text(f(1.2, y), words, pos="right", gap=0, color=colour)
