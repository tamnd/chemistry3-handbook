"""P6, Chapter 4, fig:mon-is-it-a-test. The number of the table and your number come out of one formula."""

from _p6_04 import ENERGY, FACTOR, FULL, GREY, SMALL, WAY, arrow, card, entropy, page, words

from chb.figlib import figure


@figure("p6-04-is-154-a-test", size=(FULL, 2.8), kind="map",
        alt="A flow chart. From the mass of the argon atom two arrows go through one box, the formula. One leaves it as your "
            "number, 154.85, the other one as the number of the table, 154.845. A sign says: no test. A box with a heater "
            "and a pressure gauge stands apart, and no arrow comes from it.")
def f(c):
    page(c, FULL, 2.8)
    assert abs(entropy("Ar") - 154.845) < 0.004
    card(c, 0.3, 3.6, 3.1, 5.0, ["mass of an", "atom of argon"], color=GREY)
    card(c, 4.9, 3.0, 8.1, 5.6, ["one formula", r"$h$, $k$, $T$, $p$"], color=FACTOR)
    card(c, 9.9, 4.9, 13.1, 6.2, ["you: 154.85"], color=WAY)
    card(c, 9.9, 2.4, 13.1, 3.7, ["the table:", "154.845"], color=WAY)
    for y, z in ((4.65, 5.55), (3.95, 3.05)):
        arrow(c, (3.15, y), (4.85, y), width=1.5)
        arrow(c, (8.15, y), (9.85, z), width=1.5)
    words(c, 11.5, 4.3, "They agree. No test.", size=SMALL, color=ENERGY)
    c.path([(0.3, 0.4), (8.1, 0.4), (8.1, 1.6), (0.3, 1.6)], closed=True, color=GREY, width=1.0, dash="dashed")
    words(c, 4.2, 1.22, "a heater, a pressure gauge")
    words(c, 4.2, 0.76, "nobody asked them here", size=SMALL, color=GREY)
