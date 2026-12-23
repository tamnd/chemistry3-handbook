"""A1, Chapter 11, fig:cal-waist. The bar of the answer along the range, in mg/L and in percent."""

from _a1_11 import ANALYTE, STRUT, TITRANT, back, page, plot

from chb.figlib import FULL, figure

one = lambda t: back(t, 1, 6, 5, 70, 0.0012, 0.05)
none = lambda t: back(t, None, 6, 5, 70, 0.0012, 0.05)
assert [round(one(t), 3) for t in (0, 5, 10)] == [0.030, 0.026, 0.030]
assert [round(100 * one(t) / t, 1) for t in (1, 5, 10)] == [2.8, 0.5, 0.3]


@figure("a1-11-bar-with-a-waist", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Left: the bar in milligrams per litre against the amount. With one reading it is nearly level, 0.030 at the ends and 0.026 in the middle. With no end of readings it is 0.017 at the ends and 0.010 in "
            "the middle. Right: the bar in percent of the amount falls from 5 percent at 0.6 to 0.3 percent at 10.")
def waist(c):
    page(c, FULL, 2.6)
    f = plot(c, (1.2, 1.25, 6.2, 5.45), (0, 10.3), (0, 0.034), range(0, 11, 2), (0, 0.01, 0.02, 0.03), "mg/L", "bar in mg/L")
    f.curve(one, 0, 10, color=ANALYTE, width=2.2)
    f.curve(none, 0, 10, color=TITRANT, width=2.2)
    c.segment(tuple(f(5, 0)), tuple(f(5, 0.034)), color="muted", width=0.9, dash="dashed")
    c.text(tuple(f(7.5, 0.0222)), STRUT + "one reading", color=ANALYTE)
    c.text(tuple(f(7.75, 0.0065)), STRUT + "no end of readings", color=TITRANT)
    g = plot(c, (8.05, 1.25, 13.05, 5.45), (0, 10.3), (0, 5), range(0, 11, 2), (0, 1, 2, 3, 4, 5), "mg/L", "bar in percent of the amount")
    g.curve(lambda t: 100 * one(t) / t, 0.59, 10, color=ANALYTE, width=2.2)
    g.curve(lambda t: 100 * none(t) / t, 0.34, 10, color=TITRANT, width=2.2)
    c.text(tuple(g(3.3, 4.4)), STRUT + "one reading", pos="right", color=ANALYTE)
    c.text(tuple(g(3.3, 3.6)), STRUT + "no end of readings", pos="right", color=TITRANT)
    for t, words in ((1, "2.8"), (5, "0.5"), (10, "0.3")):
        p = g(t, 100 * one(t) / t)
        c.circle(tuple(p), 0.09, n=20, fill=ANALYTE, color=ANALYTE)
        c.text((p[0] + (0.15 if t < 10 else -0.05), p[1] + 0.32), STRUT + words, pos="right" if t < 10 else "center", color=ANALYTE)
