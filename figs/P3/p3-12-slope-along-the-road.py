"""P3, Chapter 12, fig:ext-slope-along-the-road. The Gibbs energy of the water-gas mixture and its slope, at 1000 K."""

from _p3_12 import GIBBS, LEFT, RIGHT, dot, page, ph, road, slope, words

from chb.figlib import FULL, figure

COLOURS = "real"
X = 0.5453


@figure("p3-12-slope-along-the-road", size=(FULL, 3.6), kind="graph",
        alt="Two graphs over the extent from 0 to 1 mol. Above, the Gibbs energy of the mixture falls from minus 11.5 kJ to minus "
            "24.6 kJ at 0.545 mol and rises to minus 14.6 kJ. Below, the slope climbs from very negative to very positive values and "
            "passes zero at 0.545 mol.")
def slope_along(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (0, 1), (-26, -10), box=(1.6, 5.05, 11.4, 8.4))
    f.axes("", "G_\\mathrm{sys}", "", "kJ", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xticklabels=[""] * 6, yticks=(-25, -20, -15, -10))
    f.curve(road, 0, 1, color=GIBBS, width=1.8, n=400)
    g = ph.Frame(c, (0, 1), (-60, 60), box=(1.6, 0.9, 11.4, 4.2))
    g.axes("\\xi", "\\Delta G", "mol", "kJ/mol", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(-50, 0, 50))
    c.segment(g(0, 0), g(1, 0), width=0.8)
    lo, hi = 0.0315, 0.97
    assert abs(slope(lo)) < 60 and abs(slope(hi)) < 60
    g.curve(slope, lo, hi, color=GIBBS, width=1.8)
    c.segment(f(X, road(X)), g(X, -60), color="muted", width=0.8, dash="dashed")
    dot(c, f(X, road(X)))
    dot(c, g(X, 0))
    words(c, f(X, road(X)), "0.545 mol", pos="above", gap=4)
    for x0, x1, t, colour in ((0.12, 0.42, "goes to the right", RIGHT), (0.95, 0.68, "goes to the left", LEFT)):
        c.arrow(f(x0, -12.3), f(x1, -12.3), color=colour, width=1.4)
        words(c, (f(x0, 0)[0] / 2 + f(x1, 0)[0] / 2, f(0, -12.3)[1]), t, pos="below", color=colour, gap=3)
    words(c, g(0.24, -47), "slope negative", color="mutedtext")
    words(c, g(0.76, 47), "slope positive", color="mutedtext")
