"""A1, Chapter 11, fig:cal-lab-line. The blue unknown with its additions, and the row in plain water. Simulated numbers of the plan."""

from _a1_11 import ANALYTE, GREY, STRUT, TITRANT, best, dots, page, plot

from chb.figlib import FULL, figure

X = range(5)
UNKNOWN, PLAIN = (0.227, 0.321, 0.418, 0.498, 0.606), (0.0, 0.089, 0.191, 0.282, 0.369)
a, b, *_ = best(X, UNKNOWN)
p, q, *_ = best(X, PLAIN)
assert round(a / b, 1) == 2.4 and (round(b, 4), round(q, 4)) == (0.0935, 0.0931)


@figure("a1-11-lab-additions-line", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Five full blue points for the unknown with 0 to 4 millilitres of the thin blue, from 0.227 to 0.606, on a line that runs back to the axis at -2.43. Below them five open grey points for plain water, from 0 to "
            "0.369, on a line with the same slope through zero.")
def line(c):
    page(c, FULL, 2.55)
    f = plot(c, (0.6, 1.3, 13.0, 5.75), (-3, 4.5), (0, 0.66), range(-3, 5), (0, 0.2, 0.4, 0.6), "thin blue added to a cup, mL", "", yl=("",) * 4)
    c.segment(tuple(f(0, 0)), tuple(f(0, 0.67)), color="ink", width=1.0)
    c.text(tuple(f(0, 0.71)), STRUT + "signal $A$", color="mutedtext")
    f.curve(lambda t: a + b * t, 0, 4.4, color=ANALYTE, width=2.0)
    f.curve(lambda t: a + b * t, -a / b, 0, color=ANALYTE, width=1.6, dash="dashed")
    f.curve(lambda t: p + q * t, 0, 4.4, color=GREY, width=2.0)
    dots(f, X, UNKNOWN, ANALYTE, 0.1)
    dots(f, X, PLAIN, GREY, 0.1, hollow=True, width=1.6)
    c.circle(tuple(f(-a / b, 0)), 0.13, n=20, fill="white", color=TITRANT, width=1.8)
    c.text(tuple(f(-a / b, 0.05)), "$-2.43$", pos="left", color=TITRANT)
    c.text(tuple(f(2.3, 0.53)), STRUT + "the unknown", pos="left", color=ANALYTE)
    c.text(tuple(f(3.0, 0.19)), STRUT + "plain water", pos="right", color=GREY)
