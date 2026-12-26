"""M1, Chapter 1, fig:btl-problem-five-pieces. Five pieces in three liquids; the observations are invented."""

from _m1_01 import BRINE, GREY, WATER, bowl, page, slab, words

from chb.figlib import FULL, figure

LIQUIDS = ((0.94, "#8A8F98"), (1.00, WATER), (1.15, BRINE))
UP = {"A": (1, 1, 1), "B": (0, 1, 1), "C": (0, 0, 1), "D": (0, 0, 0), "E": (1, 0, 1)}


@figure("m1-01-problem-five-pieces", size=(FULL, 1.75), kind="apparatus",
        alt="Three bowls. In the liquid with 0.94 the pieces A and E are up, B, C and D are down. With 1.00 the pieces A and B are up, C, D and E are down. With 1.15 the pieces A, B, C and E are up, and D is down.")
def five(c):
    page(c, FULL, 1.75)
    for k, (rho, colour) in enumerate(LIQUIDS):
        x = 2.25 + 4.48 * k
        top, _ = bowl(c, x, 0.9, 4.35, 2.6, colour, full=0.72)
        down = [n for n in UP if not UP[n][k]]
        for j, (name, up) in enumerate(UP.items()):
            at = x + 0.68 * (j - 2) if up[k] else x + 0.68 * (down.index(name) - (len(down) - 1) / 2)
            slab(c, at, top - 0.1 if up[k] else 0.9 + 0.26, 0.55, 0.44, GREY, letter=name, k=0.65)
        words(c, x, 0.4, f"{rho:.2f} g/cm³", colour)
    for k in range(3):
        a, b = ([n for n in UP if UP[n][k] == u] for u in (1, 0))
        assert (a, b) == ((["A", "E"], ["B", "C", "D"]), (["A", "B"], ["C", "D", "E"]), (["A", "B", "C", "E"], ["D"]))[k]
