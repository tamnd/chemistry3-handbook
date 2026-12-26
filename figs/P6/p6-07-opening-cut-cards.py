"""P6, Chapter 7, fig:keq-opening. Two hundred cards are cut, shuffled and glued."""

from _p6_07 import ENERGY, FULL, GREY, SMALL, arrow, half, page, pair, places, words

from chb.figlib import figure


@figure("p6-07-opening-cut-cards", size=(FULL, 2.6), kind="drawing",
        alt="Left a pile of cards with the letters HH and a pile with DD, 100 cards each. A dashed line cuts every card in two. Middle: "
            "loose halves with H and with D lie in a heap. Right: halves glued in pairs, some with two equal letters and some with "
            "H and D, and the question how many cards say HD.")
def f(c):
    page(c, FULL, 2.6)
    for x, two, name in ((1.35, "HH", "100 cards"), (3.05, "DD", "100 cards")):
        for i in range(6):
            pair(c, x + 0.05 * i, 2.2 + 0.3 * i, two, a=0.62, blank=i < 5)
        c.segment((x + 0.25, 3.2), (x + 0.25, 4.95), color=ENERGY, width=1.0, dash="dashed")
        words(c, x + 0.15, 1.3, name)
    words(c, 2.35, 5.6, "cut", color=ENERGY)
    arrow(c, (4.1, 3.2), (4.8, 3.2))
    for i, (x, y) in enumerate(places(4, 14, 5.45, 2.0, 8.35, 4.9, 0.72)):
        half(c, x, y, "HD"[i % 2], a=0.46, turn=(37 * i) % 60 - 30)
    words(c, 6.9, 5.6, "shuffle")
    words(c, 6.9, 1.3, "400 halves")
    arrow(c, (9.0, 3.2), (9.7, 3.2))
    for i, two in enumerate(("HD", "HH", "DH", "DD", "HD", "DH")):
        pair(c, 10.7 + 1.55 * (i % 2), 4.55 - 1.15 * (i // 2), two, a=0.6)
    words(c, 11.45, 5.6, "glue")
    words(c, 11.45, 1.3, "200 cards")
    words(c, 6.73, 0.5, "How many cards say HD?", color=GREY, size=SMALL)
