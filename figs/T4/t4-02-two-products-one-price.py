"""T4, Chapter 2, fig:fed-two-products-one-price. What a tonne of A must bring when the price of B moves. On screen the interactive fed-two-products."""

from _t4_02 import ENERGY, FULL, MARK, MASS, RIGHT, WRONG, figure, graph, page, price, rect, words


@figure("t4-02-two-products-one-price", size=(FULL, 3.1), kind="graph",
        alt="On the left a falling straight line: the price that A must bring against the price of B. It goes through 156 at minus 40, 131 at 0 and 100 at 50. On the right three bars that show how A and B share the "
            "cost of 131.")
def views(c):
    page(c, FULL, 3.1)
    f = graph(c, (1.1, 1.5, 6.6, 6.6), (-40, 100), (0, 200), [-40, 0, 40, 80], [0, 50, 100, 150, 200], "price of one tonne of B", "what one tonne of A must bring")
    c.path([f(-40, price(-40)), f(100, price(100))], color=RIGHT, width=2.4)
    for b, dx, dy, pos in ((-40, 0.25, 0.25, "right"), (0, 0.15, 0.3, "right"), (50, 0.15, 0.3, "right")):
        c.circle(tuple(f(b, price(b))), 0.09, color="ink", width=0.8, fill="ink", layer=MARK)
        x, y = f(b, price(b))
        words(c, x + dx, y + dy, f"{price(b):.0f}", pos=pos)
    words(c, 10.9, 7.02, "who pays the 131 of one run")
    k, y0 = 4.2 / 156, 1.9
    c.segment((8.5, y0), (13.3, y0), color="ink", width=1.0)
    c.segment((8.5, y0 + 131 * k), (13.3, y0 + 131 * k), color=WRONG, width=1.2, dash="dashed")
    for i, b in enumerate((50, 0, -40)):
        x = 9.3 + 1.6 * i
        a, part = price(b), 0.62 * b
        rect(c, x - 0.5, y0, x + 0.5, y0 + a * k, colour=MASS, fill=MASS, k=0.6)
        words(c, x, y0 + a * k / 2, ["A", f"{a:.0f}"])
        if part > 0:
            rect(c, x - 0.5, y0 + a * k, x + 0.5, y0 + 131 * k, colour=ENERGY, fill=ENERGY, k=0.6)
            words(c, x, y0 + (a + part / 2) * k, f"B {part:.0f}")
        words(c, x, 1.4, ("B at 50", "B at 0", "B at −40")[i])
    words(c, 10.9, 0.6, "one tonne of A and 0.62 tonnes of B", colour="mutedtext")
