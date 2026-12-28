"""Q2, Chapter 7, fig:cnf-many-poor. One shape at 0 and twenty shapes at 5 kJ/mol, and their shares at 298.15 K."""
from _q2_07 import EXACT, FULL, GREY, INK, XTB, figure, page, rect, shares, words


@figure("q2-07-many-poor-against-one-good", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="On the left are levels of energy: one line at 0 kJ/mol and a row of twenty short lines at 5 kJ/mol. On the right are two bars: the one low shape has 27 percent of the molecules, and the twenty high shapes together have 73 percent.")
def crowd(c):
    page(c, FULL, 2.5)
    low, *high = shares([(1, 0)] + [(1, 5)] * 20)
    assert round(100 * low) == 27 and round(100 * sum(high)) == 73
    y0, k = 1.2, 0.68
    c.arrow((0.75, y0 - 0.15), (0.75, 5.5), color=GREY, width=0.8)
    for e in range(0, 6):
        c.segment((0.67, y0 + k * e), (0.75, y0 + k * e), color=GREY, width=0.8)
        words(c, 0.55, y0 + k * e, str(e), pos="left", gap=0)
    words(c, 0.1, 5.85, "energy, kJ/mol", pos="right", gap=0)
    c.segment((3.6, y0), (4.6, y0), color=XTB, width=2.4)
    words(c, 4.1, y0 - 0.4, "1 shape", color=XTB)
    for i in range(20):
        x = 1.15 + 0.31 * i
        c.segment((x, y0 + 5 * k), (x + 0.2, y0 + 5 * k), color=EXACT, width=2.4)
    words(c, 4.2, y0 + 5 * k + 0.45, "20 shapes", color=EXACT)
    for x, w, col, name in ((9.3, low, XTB, "the low one"), (11.9, sum(high), EXACT, "the 20 high ones")):
        rect(c, x - 0.6, y0, x + 0.6, y0 + 4.4 * w, color=col, fill=col, k=0.55)
        words(c, x, y0 + 4.4 * w + 0.3, f"{100 * w:.0f} percent")
        words(c, x, y0 - 0.4, name, color=col)
    c.segment((8.1, y0), (13.2, y0), color=INK, width=0.9)
    words(c, 10.6, 5.85, "share at 298 K")
