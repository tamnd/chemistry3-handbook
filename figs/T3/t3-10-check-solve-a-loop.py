"""T3, Chapter 10, fig:lca-check-loop. Two works that feed each other, for a check question."""

from _t3 import ENERGY, ROUND, WATER, arrow, box, dotted_box, page, says, words

from chb.figlib import figure


@figure("t3-10-check-solve-a-loop", size=(5.3, 2.6), kind="drawing",
        alt="A power station and a water works. One kilowatt hour needs 0.2 cubic metres of water. One cubic metre of water needs 0.5 kilowatt hours. A town takes 9 kilowatt hours and no water.")
def fig(c):
    page(c, 5.3, 2.6)
    box(c, 6.0, 5.0, 3.2, 1.1, "power station", strong=True)
    box(c, 6.0, 2.0, 3.2, 1.1, "water works", strong=True)
    arrow(c, [(5.2, 2.6), (5.2, 4.4)], "mass", WATER)
    arrow(c, [(6.8, 4.4), (6.8, 2.6)], "mass", ENERGY)
    words(c, 5.0, 3.5, ["0.2 m$^3$", "for 1 kWh"], pos="left")
    words(c, 7.0, 3.5, ["0.5 kWh", "for 1 m$^3$"], pos="right")
    arrow(c, [(7.65, 5.0), (10.6, 5.0)], "mass", ENERGY)
    words(c, 9.3, 5.35, "9 kWh")
    box(c, 11.8, 5.0, 2.2, 1.1, "town")
    words(c, 11.8, 2.4, ["How much do", "the two works make?"])
    says(c, 13.2, 0.5, "invented numbers")
