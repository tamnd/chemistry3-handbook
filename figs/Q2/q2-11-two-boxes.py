"""Q2, Chapter 11, fig:chg-boxes. Which results can be judged by a measurement, and which need a rule."""

from _q2_11 import FIELD, FULL, GREY, HYBRID, SMALL, page, rect, words

from chb.figlib import figure


@figure("q2-11-two-boxes", size=(FULL, 2.2), kind="drawing",
        alt="Two boxes. The left one, nature has it too, holds the dipole moment, the density, the potential at a place, the price of the first electron and the shape. The "
            "right one, needs a rule, holds the charge of an atom, the electrons in a bond, one single orbital, the energy of a level and the cloud minus free atoms.")
def fig(c):
    page(c, FULL, 2.2)
    left = (("dipole moment", "gas in a field"), ("density", "X-rays"), ("potential at a place", "X-rays, neighbours"), ("price of the first electron", "light"), ("shape", "lines of turning molecules"))
    right = (("charge of an atom", "which cut?"), ("electrons in a bond", "which share?"), ("one single orbital", "which turn?"), ("energy of a level", "which method?"), ("cloud minus free atoms", "which atoms?"))
    for x, color, name, items in ((0.1, HYBRID, "Nature has it too", left), (6.85, FIELD, "It needs a rule", right)):
        rect(c, x, 0.15, x + 6.5, 4.65, color=color, width=1.4)
        rect(c, x, 4.65, x + 6.5, 5.4, color=color, fill=color, k=0.8, width=1.4)
        words(c, x + 3.25, 5.02, name)
        for i, (a, b) in enumerate(items):
            y = 4.2 - 0.86 * i
            words(c, x + 0.25, y + 0.05, a, pos="right", gap=0)
            words(c, x + 6.3, y - 0.26, b, pos="left", gap=0, size=SMALL, color=GREY)
