"""S15, Chapter 4, fig:kar-two-cards-for-water. Two formulas for one glass of water, with the same ratio of the masses."""

from _s15 import GREY, page
from _s15_04 import card, glass, words

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

CARDS = (("HO", 1, 8), ("H2O", 2, 16))             # the formula, how many H, the number for O
assert all(o / h == 8 for _, h, o in CARDS)


@figure("s15-04-two-cards-for-water", size=(FULL, 2.35), kind="drawing",
        alt="A glass of water between two cards. The left card says HO, H = 1 and O = 8. The right card says H2O, H = 1 and O = 16. Under both cards stands the same line: 1 g of hydrogen for 8 g of oxygen.")
def cards(c):
    page(c, FULL, 2.35)
    glass(c, 6.73, 1.9, 1.7, 2.5, 0.75)
    c.text((6.73, 1.4), "one glass of water")
    for x, (f, _, o) in zip((2.5, 10.96), CARDS, strict=True):
        card(c, x, 3.6, 4.4, 3.7, colour=GREY)
        c.label((x - 0.95, 4.55), ch.tex(f), pos="center", size="Large")
        ch.molecule(c, (x + 1.0, 4.55), f, r=0.42)
        words(c, x, 3.1, f"H = 1, O = {o}", size="large")
        words(c, x, 2.25, f"{o // 8} to {o} is 1 to 8")
        c.text((x, 1.1), "1 g of hydrogen for 8 g of oxygen")
    c.text((6.73, 0.3), "Which card is right?")
