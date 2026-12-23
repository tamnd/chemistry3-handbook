"""S2, Chapter 3, fig:bck-problem-which-pot. Four pots with letters, and four blocks of ice with numbers in another order."""

from _s2 import cards, page
from _s2_03 import ice, pot
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-problem-which-pot", size=(FULL, 3.4), kind="drawing",
        alt="Upper row, empty clear pots: A is a round bowl, B is a long box, C is a thin high cup, D is a pan like a heart. Lower row, ice: 1 is long, 2 is a "
            "heart, 3 is round, 4 is thin and high.")
def problem_which_pot(c):
    page(c, FULL, 3.4)
    places = cards(c, 3.4, ["A", "B", "C", "D", "1", "2", "3", "4"])
    for a, kind in zip(places, ("bowl", "box", "cup", "heart", "box", "heart", "bowl", "cup"), strict=True):
        k = places.index(a)
        b = a.sub((0, 1.05 if kind == "heart" else 0.0), 0.84)
        if k < 4:
            pot(b, kind, None)
        else:
            ice(b, kind)
