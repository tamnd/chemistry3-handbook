"""F6, Chapter 8, fig:smo-opening. A shelf in 1874: methane with none to four hydrogens changed, and a second bottle that is not there."""

from _f6_08 import FULL, GREY, SLIP, W, WATER, board, bottle, canvas, ch, figure, say

BOTTLES = (("CH4", "methane", 0.0), ("CH3Cl", "one changed", 0.0), ("CH2Cl2", "two changed", 0.5), None, ("CHCl3", "three changed", 0.45), ("CCl4", "four changed", 0.55))


@figure("f6-08-opening-shelf-with-a-gap", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A shelf with bottles. Their labels are CH4, CH3Cl, CH2Cl2, CHCl3 and CCl4. Beside the bottle CH2Cl2 there is an empty place. A dashed outline stands there, with the label CH2Cl2, a second kind.")
def shelf(c):
    canvas(c, FULL, 2.2)
    board(c, 0.05, W - 0.05, 0.92, 0.28)
    for k, one in enumerate(BOTTLES):
        x = 1.18 + 2.22 * k
        if one is None:
            bottle(c, x, 0.94, [ch("CH2Cl2"), "second kind"], w=1.95, h=3.3, there=False)
            say(c, x, 4.95, "Is there no such bottle?", color=SLIP)
            say(c, x, 0.25, "an empty place", color=SLIP)
            continue
        name, words, level = one
        bottle(c, x, 0.94, ch(name), w=1.75, h=3.3, level=level, colour=WATER)
        say(c, x, 0.25, words, color=GREY)
