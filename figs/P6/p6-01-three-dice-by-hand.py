"""P6, Chapter 1, fig:thr-three-dice-by-hand. The triples of the sums 9 and 10 with their orders."""

from _p6_01 import FULL, GREY, MANY, WAY, many_bar, page, rect, words

from chb.figlib import figure


@figure("p6-01-three-dice-by-hand", size=(FULL, 3.0), kind="graph",
        alt="Two lists of six triples. For the sum 9: 1 2 6, 1 3 5 and 2 3 4 have six orders each, 1 4 4 and 2 2 5 "
            "have three, 3 3 3 has one, together 25. For the sum 10: 1 3 6, 1 4 5 and 2 3 5 have six orders each, "
            "2 2 6, 2 4 4 and 3 3 4 have three, together 27.")
def f(c):
    page(c, FULL, 3.0)
    for side, total in ((0, 9), (1, 10)):
        x0 = 0.3 + 6.9 * side
        triples = [(i, j, total - i - j) for i in range(1, 7) for j in range(i, 7) if j <= total - i - j <= 6]
        orders = [6 if len(set(t)) == 3 else 3 if len(set(t)) == 2 else 1 for t in triples]
        assert len(triples) == 6 and sum(orders) == {9: 25, 10: 27}[total]
        words(c, x0, 7.25, f"Sum {total}", pos="right")
        for row, (t, n) in enumerate(zip(triples, orders)):
            y = 6.2 - 0.86 * row
            for k, d in enumerate(t):
                rect(c, x0 + 0.62 * k, y, x0 + 0.62 * k + 0.54, y + 0.54, color=WAY, fill=WAY, k=0.92)
                c.text((x0 + 0.62 * k + 0.27, y + 0.27), f"{d}", pos="center", color=WAY)
            for k in range(n):
                many_bar(c, x0 + 2.3 + 0.42 * k, y + 0.1, x0 + 2.3 + 0.42 * k + 0.34, y + 0.44, step=0.12)
            c.text((x0 + 5.35, y + 0.27), f"{n}", pos="center", color=MANY)
        c.segment((x0, 1.7), (x0 + 5.7, 1.7), color=GREY)
        words(c, x0, 1.25, "ways together", pos="right")
        c.text((x0 + 5.35, 1.25), f"{sum(orders)}", pos="center", color=MANY)
    words(c, 0.3, 0.45, "one small square for each order", pos="right", color=GREY)
