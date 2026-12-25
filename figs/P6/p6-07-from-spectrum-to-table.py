"""P6, Chapter 7, fig:keq-to-table. How a number for a small gas gets into a table."""

from _p6_07 import ENERGY, FACTOR, FULL, GREY, MANY, SMALL, STORE, WAY, arrow, card, page, rungs, words

from chb.figlib import figure


@figure("p6-07-from-spectrum-to-table", size=(FULL, 2.6), kind="drawing",
        alt="Upper row: a spectrum with lines gives a ladder of levels, the ladder gives the sum q, and the sum gives the entropy and the heats. "
            "Lower row: one heat of a reaction gives the floor. Both rows end in one table, and the table gives K at each temperature.")
def f(c):
    page(c, FULL, 2.6)
    top, low = 5.0, 2.0
    c.path([(0.3, top - 0.6), (2.7, top - 0.6), (2.7, top + 0.6), (0.3, top + 0.6)], closed=True, color=STORE, width=0.9)
    for i, high in enumerate((0.3, 0.65, 0.9, 1.0, 0.95, 0.8, 0.6, 0.42, 0.28, 0.17)):
        c.segment((0.5 + 0.222 * i, top - 0.6), (0.5 + 0.222 * i, top - 0.6 + high), color=WAY, width=1.5)
    words(c, 1.5, top + 0.95, "spectrum", size=SMALL)
    arrow(c, (2.85, top), (3.75, top))
    rungs(c, 3.95, 5.35, top - 0.6, 0.06, [j * (j + 1) for j in range(5)], color=MANY)
    words(c, 4.65, top + 0.95, "ladder", size=SMALL)
    arrow(c, (5.55, top), (6.45, top))
    card(c, 6.6, top - 0.6, 8.2, top + 0.6, "$q$", color=FACTOR)
    words(c, 7.4, top + 0.95, "sum", size=SMALL)
    arrow(c, (8.35, top), (9.25, top))
    card(c, 9.4, top - 0.6, 13.1, top + 0.6, ["entropy and heats", "at each temperature"], color=FACTOR, size=SMALL)
    card(c, 0.3, low - 0.6, 4.3, low + 0.6, ["one heat of a reaction,", "or the end of a spectrum"], color=STORE, size=SMALL)
    arrow(c, (4.45, low), (5.35, low))
    card(c, 5.5, low - 0.6, 8.2, low + 0.6, "the floor", color=ENERGY)
    arrow(c, (8.35, low), (9.25, low))
    c.arrow((11.25, top - 0.75), (11.25, low + 0.95), width=1.1)
    for i in (0, 2):
        c.segment((9.4, low - 0.8 + 0.5 * (i + 0.3)), (13.1, low - 0.8 + 0.5 * (i + 0.3)), color=GREY, width=0.4)
    c.path([(9.4, low - 0.8), (13.1, low - 0.8), (13.1, low + 0.8), (9.4, low + 0.8)], closed=True, width=1.1)
    words(c, 11.25, low, "table", color="ink")
    words(c, 11.0, 0.65, "and from it $K$ at each temperature", size=SMALL, color=GREY)
