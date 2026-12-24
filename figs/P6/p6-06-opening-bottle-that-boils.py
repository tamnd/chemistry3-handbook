"""P6, Chapter 6, fig:oph-opening. A perfect bottle of liquid hydrogen on five days."""

from _p6_06 import FACTOR, FULL, GREY, SMALL, STORE, arrow, liquid_left, ortho_left, page, random, rect, words

from chb.figlib import figure


@figure("p6-06-opening-bottle-that-boils", size=(FULL, 2.9), kind="drawing",
        alt="Five bottles with double walls and an open neck, on day 0, 1, 3, 10 and 30. The liquid stands at 100, 82, 64, 45 and "
            "36 percent. Out of each neck comes gas, less and less with the days. No heat comes through the walls.")
def f(c):
    page(c, FULL, 2.9)
    rnd = random.Random(6)
    for i, (day, gas) in enumerate(((0, 1.15), (1, 0.95), (3, 0.75), (10, 0.5), (30, 0.3))):
        x, y0, h, w = 1.45 + 2.64 * i, 1.35, 3.6, 0.72
        left = liquid_left(ortho_left(24 * day))
        for a, b in ((w + 0.24, 1.2), (w, 0.9)):                                 # the two walls with nothing between them
            g = a - w
            c.path([(x - 0.3 - g, y0 + h + 0.85), (x - 0.3 - g, y0 + h + 0.45), (x - a, y0 + h + 0.1), (x - a, y0 - g), (x + a, y0 - g),
                    (x + a, y0 + h + 0.1), (x + 0.3 + g, y0 + h + 0.45), (x + 0.3 + g, y0 + h + 0.85)], width=b)
        top = y0 + h * left
        rect(c, x - w + 0.03, y0 + 0.03, x + w - 0.03, top, color=FACTOR, fill=FACTOR, k=0.72, width=0.6)
        for _ in range(int(2 + 9 * gas)):
            c.circle((x + rnd.uniform(-0.55, 0.55), rnd.uniform(y0 + 0.2, top - 0.15)), rnd.uniform(0.04, 0.08), color=FACTOR, fill="white",
                     width=0.6)
        arrow(c, (x, y0 + h + 0.55), (x, y0 + h + 0.75 + gas), color=FACTOR, width=0.8 + 1.4 * gas)
        words(c, x, 0.6, f"day {day}")
        words(c, x, 0.15, f"{100 * left:.0f} \\%", color=FACTOR)
    words(c, 0.3, 7.05, "gas goes out", pos="right", size=SMALL, color=FACTOR)
    words(c, 13.2, 7.05, "a perfect wall: no heat comes in", pos="left", size=SMALL, color=GREY)
    c.segment((10.75, 6.85), (10.62, 4.4), color=STORE, width=0.5)
