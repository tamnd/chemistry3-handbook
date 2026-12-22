"""F3, Chapter 5, fig:bud-ten-coins. Ten coins of a known mass on the scale, and what they say about its factor."""

from _f3_04 import kitchen_scale
from _f3_05 import COIN_LINE, COINS_SHOWN, FACTOR, LATER, MEAN, READ

from chb.figlib import BACK, FULL, figure, tint


@figure("f3-05-ten-coins", size=(FULL * 0.95, 2.1), kind="story",
        alt="Left, ten coins in two piles on a kitchen scale; the display shows 76.3 grams, and the coins have 75.2 grams. Right, an axis for "
            "the factor of the scale from 0.98 to 1.02 with a flat block over the whole range, our guess, and a narrow range at 1.0145, what "
            "the coins say.")
def ten_coins(c):
    c.segment((-5, 0), (5, 0), color="muted", width=0.8, layer=BACK)
    top = kitchen_scale(c, 0, 0, f"{COINS_SHOWN} g", w=7.5)
    for x in (-1.4, 1.4):
        for i in range(5):
            c.rounded_rect(x - 1.1, top + 0.05 + 0.42 * i, x + 1.1, top + 0.4 + 0.42 * i, 0.08, color=LATER, width=0.8, fill=tint(LATER, 0.6))
    c.text((0, 5.0), "10 coins of 1 euro, 75.2 g")
    x0, unit, y = 9.0, 300.0, 1.8

    def x(v):
        return x0 + unit * (v - 0.98)

    c.polygon([(x(0.98), y), (x(1.02), y), (x(1.02), y + 1.5), (x(0.98), y + 1.5)], color=READ, width=0.8, fill=tint(READ, 0.7))
    c.segment((x(0.977), y), (x(1.023), y), width=0.8)
    for v in (0.98, 0.99, 1.0, 1.01, 1.02):
        c.segment((x(v), y), (x(v), y - 0.2), width=0.8)
        c.text((x(v), y - 0.75), f"{v:.2f}", size="footnotesize")
    c.text((x(1.0), y - 1.7), "factor of the scale")
    c.text((x(0.996), y + 0.75), "our guess", color=READ)
    u = FACTOR * COIN_LINE / 100
    c.polygon([(x(FACTOR - u), y), (x(FACTOR + u), y), (x(FACTOR + u), y + 2.6), (x(FACTOR - u), y + 2.6)], color=MEAN, width=0.8, fill=MEAN)
    c.text((x(FACTOR), y + 3.2), "the coins: 1.0145", color=MEAN)
