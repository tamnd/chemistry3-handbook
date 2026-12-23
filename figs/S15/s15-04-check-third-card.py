"""S15, Chapter 4, fig:kar-check-third-card. A card with HO2 and an empty place for the number of oxygen."""

from _s15 import GREY, STRUT, page, pocket_scale
from _s15_04 import card, words

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SHAPES = {"HO2": [("H", 0.0, 0.62), ("O", -0.39, 0.0), ("O", 0.39, 0.0)]}
assert 8 / 2 == 4


@figure("s15-04-check-third-card", size=(0.85 * FULL, 1.6), kind="drawing",
        alt="A card with the formula HO2, the line H = 1 and O = question mark, and a drawing of one H with two O. Beside it two scales: hydrogen 1 g and oxygen 8 g.")
def third(c):
    page(c, 0.85 * FULL, 1.6)
    card(c, 3.0, 2.05, 5.2, 3.0, colour=GREY)
    c.label((1.8, 2.75), r"\mathrm{HO_2}", pos="center", size="Large")
    ch.molecule(c, (4.1, 2.75), "HO2", r=0.4, shapes=SHAPES)
    words(c, 3.0, 1.15, "H = 1, O = ?", size="large")
    for x, t, g in ((7.4, "hydrogen", "1 g"), (10.0, "oxygen", "8 g")):
        pocket_scale(c, x, 1.7, g, w=2.2)
        c.text((x, 1.25), STRUT + t)
