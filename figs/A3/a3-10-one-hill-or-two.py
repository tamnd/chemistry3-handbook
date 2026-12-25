"""A3, Chapter 10: one hill or two."""

from _a3_10 import ANALYTE, DISTURB, INK, Graph, hill, many, page, words
from chb.figlib import FULL, figure


@figure("a3-10-one-hill-or-two", size=(FULL, 2.35), aspect="auto", kind="spectrum",
        alt="Three pictures of the same two ions, 195.0877 and 195.1240. With a resolution of 1,000 there is one wide hill between "
            "them. With 5,000 the top has a small dip. With 20,000 there are two narrow hills with an empty valley.")
def one_hill_or_two(c):
    page(c, FULL, 2.35)
    a, b = 195.0877, 195.1240
    for k, r in enumerate((1000, 5000, 20000)):
        wide = 195.1 / r
        x0 = 0.35 + 4.45 * k
        lo, hi = 194.95, 195.26
        g = Graph(c, (lo, hi), (0, 2.2 if k == 0 else 1.45 if k == 1 else 1.2), (x0, 1.35, 3.9, 3.4), [(195.0, "195.0"), (195.1, "195.1"), (195.2, "195.2")], [], "$m/z$", "")
        for m, ink in ((a, ANALYTE), (b, DISTURB)):
            c.path([g(u, hill(u, m, wide)) for u, _ in many(lambda u: 0, lo, hi, 500)], color=ink, width=1.1, dash="solid" if ink == ANALYTE else "dashed")
        c.path([g(u, hill(u, a, wide) + hill(u, b, wide)) for u, _ in many(lambda u: 0, lo, hi, 500)], color=INK, width=1.9)
        words(c, x0 + 1.95, 5.5, f"$R = {r:,}$".replace(",", "{,}"))
        words(c, x0 + 1.95, 5.08, ("one hill", "a dip", "two hills")[k], "mutedtext")
