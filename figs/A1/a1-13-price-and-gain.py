"""A1, Chapter 13, fig:ubg-price. What four offers cost, and the total that each of them leaves."""

from _a1_13 import (
    END,
    GLASS,
    IODINE,
    REPEATS,
    RIGHT,
    STRUT,
    TOTAL,
    W,
    dot,
    graph,
    page,
    total,
)
from chb.figlib import FULL, figure

H = 2.75
OFFERS = (("a better balance", 1000, total(0.30, 0.60, 0.01, 0.40), GLASS, "below"), ("fresh standard", 300, total(0.05, 0.60, 0.10, 0.40), IODINE, "right"),
          ("twenty tablets", 200, total(0.30, 0.60, 0.10, 0.20), REPEATS, "below"), ("light with a sensor", 500, total(0.30, 0.30, 0.10, 0.40), END, "right"))
assert [f"{o[2]:.2f}" for o in OFFERS] == ["0.78", "0.73", "0.71", "0.59"]


@figure("a1-13-price-and-gain", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph of the total left against the price in dollars. The balance costs 1,000 and leaves 0.78, almost on the dashed line of today at 0.79. A fresh standard costs 300 and leaves 0.73. "
            "Twenty tablets cost 200 and leave 0.71. A light with a sensor costs 500 and leaves 0.59.")
def offers(c):
    page(c, FULL, H)
    f = graph(c, (0, 1150), (0.5, 0.85), (1.3, 1.2, W - 0.2, 6.0), "price in dollars", "total that is left, in percent", range(0, 1001, 200), [0.5, 0.6, 0.7, 0.8],
              ["0", "200", "400", "600", "800", r"1{,}000"], ["0.5", "0.6", "0.7", "0.8"])
    c.segment(f(0, TOTAL), f(1150, TOTAL), color="ink", width=1.2, dash="dashed")
    c.text(f(1140, 0.82), STRUT + "today 0.79", pos="left")
    for name, price, u, colour, pos in OFFERS:
        dot(c, f(price, u), colour, 0.13)
        c.text(f(price, u), STRUT + f"{name} {u:.2f}", pos=pos, gap=6)
    c.arrow(f(190, 0.60), f(40, 0.525), color=RIGHT, width=1.6)
    c.text(f(200, 0.60), STRUT + "cheap and sure", pos="above", color=RIGHT, gap=3)
