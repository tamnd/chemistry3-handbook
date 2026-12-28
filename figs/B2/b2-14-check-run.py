"""B2, Chapter 14, check run."""

from _b2_14 import curve, graph, math, page, payers, words

from chb.figlib import FULL, figure

H = 2.5


@figure("b2-14-check-run", size=(FULL, H), kind="graph",
        alt="Three curves without names against the time on an axis of factors of ten. One falls from near 1 to zero, one has a hill near half a minute, and one rises.")
def f(c):
    page(c, FULL, H)
    lo, hi = 0.0, math.log10(1800)
    f = graph(c, (lo, hi), (0, 1), (1.1, 1.4, 13.0, 5.5), [math.log10(t) for t in (1, 3, 10, 30, 60, 180, 600, 1800)], (0, 0.25, 0.5, 0.75, 1), "time from the start", "share of the ATP",
              xl=[r"1\ \mathrm{s}", r"3\ \mathrm{s}", r"10\ \mathrm{s}", r"30\ \mathrm{s}", r"1\ \mathrm{min}", r"3\ \mathrm{min}", r"10\ \mathrm{min}", r"30\ \mathrm{min}"], yl=["0", "0.25", "0.5", "0.75", "1"], down=0.9)
    assert round(payers(60, 12, 60)[2], 2) == 0.63
    for j, (dash, at, y) in enumerate((("solid", 0.35, 0.93), ("dashed", 1.45, 0.66), ("dotted", 2.6, 0.9))):
        curve(c, f, lambda u, j=j: payers(10**u, 12, 60)[j], lo, hi, "ink", width=2.0, dash=dash)
        words(c, *f(at, y), "PQR"[j])
