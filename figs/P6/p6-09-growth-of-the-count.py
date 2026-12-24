"""P6, Chapter 9, fig:lef-growth. The full counts for square sheets with joined edges."""

from _p6_09 import FULL, GREY, MANY, SHEETS, STORE, each, page, words
from chb.figlib import figure


def spaced(n):
    return f"{n:,}".replace(",", r"\,") if n >= 10000 else str(n)


@figure("p6-09-growth-of-the-count", size=(FULL, 2.1), kind="drawing",
        alt="A table. Molecules 4, 9, 16, 25, 36. Lines 8, 18, 32, 50, 72. Good ways 18, 148, 2970, 143224, 16448400. For each molecule "
            "2.060, 1.742, 1.648, 1.608, 1.587. Short count, 1.5 to the power of the molecules: 5, 38, 657, 25251, 2184164.")
def f(c):
    page(c, FULL, 2.1)
    xs = (1.9, 3.7, 7.2, 10.1, 13.0)
    for x, s in zip(xs, ("molecules", "lines", "ways, all counted", "for each molecule", "short count")):
        words(c, x, 4.9, s, pos="left", color=STORE)
    c.segment((0.2, 4.55), (13.2, 4.55), color=STORE, width=0.8)
    for i, n in enumerate((4, 9, 16, 25, 36)):
        y = 4.1 - 0.8 * i
        row = (str(n), str(2 * n), spaced(SHEETS[n]), f"{each(n):.3f}", spaced(round(1.5**n)))
        for j, (x, s) in enumerate(zip(xs, row)):
            words(c, x, y, s, pos="left", color=MANY if j == 2 else "ink")
        if i < 4:
            c.segment((0.2, y - 0.4), (13.2, y - 0.4), color=GREY, width=0.3)
    assert [round(1.5**n) for n in (4, 9, 16, 25, 36)] == [5, 38, 657, 25251, 2184164]
