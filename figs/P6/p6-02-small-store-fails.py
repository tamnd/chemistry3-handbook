"""P6, Chapter 2, fig:bol-small-store. The full count for small stores beside the factor."""

from _p6_02 import FACTOR, FULL, MARK, bars, page, sharings, words

from chb.figlib import figure


@figure("p6-02-small-store-fails", size=(FULL, 2.5), kind="graph",
        alt="Three sets of bars for a molecule with 0 to 4 packets. With 2 places: 0.40, 0.30, 0.20, 0.10 and 0. "
            "With 5 places: 0.45, 0.27, 0.15, 0.08 and 0.03. With 20 places: 0.49, 0.26, 0.13, 0.07 and 0.03. The "
            "points of the factor are 0.50, 0.25, 0.125, 0.0625 and 0.031.")
def f(c):
    page(c, FULL, 2.5)
    told = {2: (0.4, 0.3, 0.2, 0.1, 0), 5: (0.4545, 0.2727, 0.1515, 0.0758, 0.0325), 20: (0.4878, 0.2561, 0.1313, 0.0657, 0.0319)}
    for i, (n, row) in enumerate(told.items()):
        x = 0.55 + 4.4 * i
        p = [sharings(n, n + 1 - j) / sharings(n + 1, n + 1) for j in range(5)]
        assert all(abs(a - b) < 0.0002 for a, b in zip(p, row)), (n, p)
        bars(c, x, 1.3, p, 8.0, width=0.55, gap=0.15, names="01234")
        pts = [(x + 0.7 * j + 0.275, 1.3 + 8.0 * 0.5 ** (j + 1)) for j in range(5)]
        c.path(pts, color=FACTOR, width=1.2)
        for q in pts:
            c.circle(q, 0.08, color=FACTOR, width=0.5, fill=FACTOR, layer=MARK)
        words(c, x + 1.75, 5.85, f"{n} places")
    words(c, 6.7, 0.4, "packets of the molecule")
