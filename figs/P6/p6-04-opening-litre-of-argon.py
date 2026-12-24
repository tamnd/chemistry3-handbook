"""P6, Chapter 4, fig:mon-opening. A litre of argon on a balance, and the question of the chapter."""

from _p6_04 import BAR, FACTOR, FULL, GREY, K_B, MASS, ROOM, SMALL, WAY, arrow, card, disc, page, places, rect, words

from chb.figlib import figure


@figure("p6-04-opening-litre-of-argon", size=(FULL, 2.6), kind="drawing",
        alt="A closed cube of one litre with some atoms of argon stands on a balance. The display shows 1.612 grams. "
            "An arrow leads to a card with the question: what is the entropy, with four figures, when nobody "
            "measures a heat?")
def f(c):
    page(c, FULL, 2.6)
    grams = MASS["Ar"] * 1.66053906892e-24 * BAR * 1e-3 / (K_B * ROOM)
    assert round(grams, 3) == 1.612
    x, y, a, d = 1.2, 2.0, 2.9, 0.75
    for p, q in (((x + d, y + d), (x + a + d, y + d)), ((x + d, y + d), (x + d, y + a + d)), ((x, y), (x + d, y + d))):
        c.segment(p, q, color=GREY, width=0.7, dash="dashed")
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, width=1.2)
    c.path([(x, y + a), (x + d, y + a + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, width=1.2)
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d)], width=1.2)
    for p in places(4, 15, x + 0.3, y + 0.3, x + a - 0.2, y + a - 0.2, 0.5):
        disc(c, *p, r=0.09)
    rect(c, 0.7, 1.72, 5.4, 1.97, fill=GREY, k=0.6)
    rect(c, 1.0, 0.55, 5.1, 1.72, fill=GREY, k=0.85, width=1.1)
    rect(c, 2.1, 0.78, 4.0, 1.48, fill="#FFFFFF", k=0.0)
    words(c, 3.05, 1.13, "1.612 g")
    words(c, 3.05, 0.22, "The empty vessel counts as zero.", size=SMALL, color=GREY)
    words(c, 5.35, 5.2, "1 litre of argon", pos="right", color=WAY)
    words(c, 5.35, 4.72, "25 °C, 1 bar", pos="right", color=WAY)
    arrow(c, (5.6, 2.6), (7.1, 2.6), width=1.6)
    card(c, 7.35, 1.2, 13.1, 4.0, ["What is its entropy,", "to four figures,", "when nobody measures", "a heat?"], color=FACTOR)
