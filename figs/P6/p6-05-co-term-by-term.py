"""P6, Chapter 5, fig:stp-co-terms. The sum of CO at 10 K, one line for each level, with bars."""

from _p6_05 import CO, ENERGY, FACTOR, FULL, GREY, MANY, SMALL, WAY, exp, page, rect, terms, words

from chb.figlib import figure

T = 10


@figure("p6-05-co-term-by-term", size=(FULL, 2.9), kind="graph",
        alt="A table for CO at 10 kelvin. Levels 0 to 5 with 1, 3, 5, 7, 9 and 11 states; energies 0, 5.5, 16.6, 33.2, 55.3 and "
            "83.0 kelvin; terms 1, 1.7253, 0.9511, 0.2533, 0.0356 and 0.0027; shares 25.2, 43.5, 24.0, 6.4, 0.9 and 0.1 "
            "percent. The bar of J = 1 is the longest. The sum is 3.9681.")
def f(c):
    page(c, FULL, 2.9)
    w = terms(T / CO, 9)
    q = sum(w)
    top = 6.75
    xs = (0.7, 2.0, 3.6, 5.2, 6.9, 8.5)
    for x, s, color in zip(xs, ("$J$", "states", "energy / K", "factor", "term", "share"), ("ink", MANY, ENERGY, FACTOR, WAY, "ink")):
        words(c, x, top, s, color=color)
    c.segment((0.3, top - 0.35), (13.1, top - 0.35), width=0.7)
    for j in range(6):
        y = top - 0.8 - 0.75 * j
        e = j * (j + 1) * CO
        cells = (str(j), str(2 * j + 1), f"{e:.1f}" if j else "0", f"{exp(-e / T):.4f}" if j else "1", f"{w[j]:.4f}" if j else "1",
                 f"{100 * w[j] / q:.1f}" + r" \%")
        for x, s, color in zip(xs, cells, ("ink", MANY, ENERGY, FACTOR, WAY, "ink")):
            words(c, x, y, s, color=color)
        rect(c, 9.45, y - 0.24, 9.45 + 2.0 * w[j], y + 0.24, color=WAY, fill=WAY, k=0.6)
    y = top - 0.8 - 0.75 * 6
    c.segment((0.3, y + 0.38), (13.1, y + 0.38), width=0.7)
    words(c, 3.9, y, r"all others together: 0.0001", size=SMALL, color=GREY)
    assert round(sum(w[6:]), 4) == 0.0001 and round(q, 4) == 3.9681
    words(c, 6.9, y, f"{q:.4f}", color=WAY)
    words(c, 8.5, y, r"100 \%")
    c.segment((9.45, y + 0.38), (9.45, top - 0.35), width=0.7)
    words(c, 9.6, y, "sum: about four states", pos="right", size=SMALL, color=GREY)
