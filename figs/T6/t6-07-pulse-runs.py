"""T6, Chapter 7, section 2. One pulse in three vessels, at the time of half a space time. The moving form changes the vessel and the time."""

from _t6 import REAL, TANK, TUBE, curve, page, plot, says, under, words
from _t6_07 import FULL, figure, same, tanks_e, tanks_f

H = 2.75


@figure("t6-07-pulse-runs", size=(FULL, H), kind="graph",
        alt="Three graphs of what leaves a vessel after a pulse, with the part shaded that has left after half a space time. A tank: the curve starts at its highest point and falls, 39 of 100 are out. Three tanks in a row: a hill, 19 of 100 are out. A tube: a single line at one space time, nobody is out.")
def way(c):
    page(c, FULL, H)
    for k, (name, n, colour, out) in enumerate((("one tank", 1, TANK, 39), ("three tanks in a row", 3, REAL, 19), ("a tube", 0, TUBE, 0))):
        x = 0.75 + 4.4 * k
        at = plot(c, (x, 1.6, x + 3.5, 5.0), (0, 2.6), (0, 1.1), (0, 1, 2), ())
        if n:
            same(100 * tanks_f(n, 0.5), out, 0)
            under(c, at, lambda t, n=n: tanks_e(n, t), 0, 0.5, colour, share=0.5)
            curve(c, at, lambda t, n=n: tanks_e(n, t), 0, 2.6, colour=colour, width=2.2)
        else:
            c.segment(at(1, 0), at(1, 1.1), color=colour, width=3)
        c.segment(at(0.5, 0), at(0.5, 1.1), width=0.9, dash="dashed")
        words(c, x + 1.75, 6.3, name, colour=colour)
        words(c, x + 1.75, 5.75, f"{out} of 100 are out" if out else "nobody is out", colour="mutedtext")
    words(c, 6.9, 0.8, r"time in units of $\tau$; the dashed line stands at one half", colour="mutedtext")
    says(c, 13.3, 0.3, "computed")
