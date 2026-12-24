"""P6, Chapter 2, fig:bol-three-views. Warm water as a number, a ladder and a curve (drawn, not measured)."""

from _p6_02 import BACK, ENERGY, FACTOR, FILL, FULL, WAY, arrow, levels, page, pl, rect, rounded, shares, words

from chb.figlib import figure


@figure("p6-02-three-views-warming", size=(FULL, 2.6), kind="drawing",
        alt="On the left a beaker with a thermometer. In the middle a ladder with twenty molecules: ten, five, "
            "three, one and one from the lowest level up. On the right a falling curve with bars, each half of the "
            "one before.")
def f(c):
    page(c, FULL, 2.6)
    x0 = 0.5                                               # the beaker
    rect(c, x0, 1.2, x0 + 2.6, 3.6, color=None, fill="#1D4ED8", k=0.88, layer=BACK)
    c.path([(x0, 4.4), (x0, 1.2), (x0 + 2.6, 1.2), (x0 + 2.6, 4.4)], width=1.1)
    c.segment((x0, 3.6), (x0 + 2.6, 3.6), width=0.7, color=WAY)
    rect(c, x0 + 1.15, 1.75, x0 + 1.45, 5.4, fill="white", width=0.9, k=1)
    rect(c, x0 + 1.24, 1.8, x0 + 1.36, 4.3, color=None, fill=ENERGY, k=0.1)
    c.circle((x0 + 1.3, 1.75), 0.24, color=ENERGY, width=0.9, fill=ENERGY)
    words(c, x0 + 1.6, 4.9, "40 °C", pos="right")
    words(c, x0 + 1.3, 0.55, "one number")
    counts = rounded([20 * s for s in shares(range(5), 0.5)], 20)
    assert counts == [10, 5, 3, 1, 1]
    levels(c, 4.9, 8.0, 1.3, 0.95, range(5), counts)
    arrow(c, (4.5, 1.2), (4.5, 5.6))
    words(c, 4.5, 5.9, "energy", color=ENERGY)
    words(c, 6.45, 0.55, "many molecules")
    f = pl.Frame(c, (0, 5), (0, 1.05), box=(9.2, 1.3, 13.0, 5.5))
    f.axes("", "", xticks=(), yticks=(), grid=False, over=0.15)
    for i in range(5):
        (a, b), (d, e) = f(i + 0.1, 0), f(i + 0.75, 0.5**i)
        rect(c, a, b, d, e, color=None, fill=FACTOR, k=0.7, layer=FILL)
    f.curve(lambda x: 0.5 ** (x - 0.42), 0.35, 4.9, color=FACTOR, width=1.5)
    words(c, 11.1, 0.55, "one share for each step")
