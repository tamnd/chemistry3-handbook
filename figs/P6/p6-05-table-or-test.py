"""P6, Chapter 5, fig:stp-table-or-test. Two roads to the entropy of a gas."""

from _p6_05 import ENERGY, FULL, GREY, SMALL, STORE, WAY, arrow, card, page, words

from chb.figlib import figure

GAS = ["entropy", "of the gas"]


@figure("p6-05-table-or-test", size=(FULL, 3.1), kind="drawing",
        alt="Two rows of three boxes. The road of light: mass and levels, sums over states, an entropy. The road of heat: a crystal "
            "near zero, a heater and all jumps, an entropy. Between the two last boxes stands: equal? This is the test. Oxygen: "
            "yes. Carbon monoxide: 4.6 less. Steam: 3.4 less.")
def f(c):
    page(c, FULL, 3.1)
    for y, name, color, boxes in ((5.75, "the road of light", WAY, (["mass, and levels", "from a spectrum"], ["add up", "the states"], GAS)),
                                  (1.75, "the road of heat", ENERGY, (["a crystal", "near zero"], ["a heater,", "and all jumps"], GAS))):
        words(c, 0.4, y + 1.2, name, pos="right", color=color)
        for i, rows in enumerate(boxes):
            x = 0.4 + 3.4 * i
            card(c, x, y - 0.75, x + 2.7, y + 0.75, rows, color=color)
            if i:
                arrow(c, (x - 0.62, y), (x - 0.08, y), color=color, width=1.4)
    x = 8.55
    c.segment((x, 2.6), (x, 4.9), color=STORE, width=1.2, arrow="<->")
    words(c, x - 0.25, 3.75, "equal? This is the test", pos="left", color=STORE)
    for i, (g, s) in enumerate((("oxygen", "yes"), ("carbon monoxide", "4.6 less"), ("steam", "3.4 less"))):
        words(c, 8.9, 4.2 - 0.48 * i, g, pos="right", size=SMALL)
        words(c, 13.1, 4.2 - 0.48 * i, s, pos="left", size=SMALL)
    words(c, 10.15, 5.75, "most tables", pos="right", size=SMALL, color=GREY)
    words(c, 10.15, 5.35, "print this", pos="right", size=SMALL, color=GREY)
