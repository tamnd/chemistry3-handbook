"""P6, Chapter 4, fig:mon-check-zinc. Eight cards for the test with zinc."""

from _p6_04 import FULL, GREY, SMALL, card, page, words

from chb.figlib import figure


@figure("p6-04-check-vapour-of-another-metal", size=(FULL, 2.8), kind="drawing",
        alt="Eight cards. A: mass of an atom. B: vapour pressure at several temperatures. C: heat capacity of the liquid. D: "
            "heat capacity of the solid, from the cold on. E: heat of melting. F: density. G: colour. H: entropy of the "
            "vapour from a table.")
def f(c):
    page(c, FULL, 2.8)
    cards = (["mass", "of an atom"], ["vapour pressure", "at several", "temperatures"], ["heat capacity", "of the liquid"],
             ["heat capacity", "of the solid,", "from the cold on"], ["heat", "of melting"], ["density"], ["colour"],
             ["entropy of", "the vapour,", "from a table"])
    for i, rows in enumerate(cards):
        x, y = 0.25 + 3.28 * (i % 4), 3.75 - 3.4 * (i // 4)
        card(c, x, y, x + 3.08, y + 2.9, rows, color=GREY, k=0.93, size=SMALL)
        words(c, x + 0.35, y + 2.5, "ABCDEFGH"[i])
