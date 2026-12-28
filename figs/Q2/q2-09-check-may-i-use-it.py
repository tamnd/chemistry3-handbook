"""Q2, Chapter 9, fig:spr-check-use. Six tasks for a force field of the kind in this chapter."""

from _q2_09 import FIELD, FULL, card, page

from chb.figlib import figure


@figure("q2-09-check-may-i-use-it", size=(FULL, 2.4), kind="drawing",
        alt="Six cards. A: the shapes of octane at 300 kelvin. B: the heat of burning of octane. C: the density of a mixture of two liquids. D: the way of a proton through "
            "water. E: a chain that nobody has made, with a kind of bond that the list does not have. F: the neighbours of ethanol in water.")
def fig(c):
    page(c, FULL, 2.4)
    tasks = (("the shapes of octane", "at 300 K"), ("the heat of burning", "of octane"), ("the density of a mixture", "of two liquids"),
             ("the way of a proton", "through water"), ("a molecule with a kind of", "bond not in the list"), ("the neighbours of", "ethanol in water"))
    for i, lines in enumerate(tasks):
        x, y = 0.3 + 4.32 * (i % 3), 3.2 - 2.75 * (i // 3)
        card(c, x, y, x + 4.2, y + 2.45, [f"{'ABCDEF'[i]}", *lines], color=FIELD, k=0.94)
