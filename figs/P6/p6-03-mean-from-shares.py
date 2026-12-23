"""P6, Chapter 3, fig:prt-mean-from-shares. The mean energy of the levels 0, 1 and 3, line by line."""

from _p6_03 import ENERGY, FACTOR, FILL, FULL, GREY, SMALL, WAY, page, rect, words

from chb.figlib import figure


@figure("p6-03-mean-from-shares", size=(FULL, 2.9), kind="drawing",
        alt="A table with the levels 3, 1 and 0 from the top down. The factors are 0.500, 0.794 and 1, the shares "
            "0.218, 0.346 and 0.436, and the shares multiplied by the energy 0.654, 0.346 and 0. The last line has "
            "the sums 2.294, 1.000 and 1.000. Bars show each number.")
def f(c):
    page(c, FULL, 2.9)
    x = 0.5 ** (1 / 3)
    w = {0: 1.0, 1: x, 3: x**3}
    q = sum(w.values())
    rows = [(e, w[e], w[e] / q, e * w[e] / q) for e in (3, 1, 0)]
    assert abs(sum(r[3] for r in rows) - 1) < 5e-4, rows
    heads = ("energy", "factor", "share", "share $\\times$ energy")
    left, wide = (0.6, 2.7, 6.1, 9.4), 1.75
    for j, s in enumerate(heads):
        words(c, left[j], 6.75, s, pos="right")
    c.segment((0.5, 6.4), (13.0, 6.4), width=0.8)
    for i, row in enumerate(rows):
        y = 5.6 - 1.15 * i
        words(c, left[0] + 0.5, y, str(row[0]))
        for j, color in ((1, FACTOR), (2, WAY), (3, ENERGY)):
            if row[j] > 0:
                rect(c, left[j], y - 0.27, left[j] + wide * row[j], y + 0.27, color=color, fill=color, k=0.6, width=0.7, layer=FILL)
            words(c, left[j] + wide * row[j] + 0.12, y, f"{row[j]:.3f}" if row[j] else "0", pos="right", size=SMALL)
    c.segment((0.5, 2.5), (13.0, 2.5), width=0.8)
    words(c, left[0], 1.9, "together", pos="right")
    for j, color, s in ((1, FACTOR, f"{q:.3f} = $q$"), (2, WAY, "1.000"), (3, ENERGY, "1.000 = mean energy")):
        words(c, left[j], 1.9, s, pos="right", color=color)
    words(c, 6.7, 0.8, "The energy is in units of the first step.", color=GREY)
