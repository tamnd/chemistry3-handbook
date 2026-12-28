"""Q2, Chapter 9, fig:spr-survive. Which questions need electrons and which only shapes."""

from _q2_09 import FULL, HF, grid_table, page

from chb.figlib import figure


@figure("q2-09-questions-that-survive", size=(FULL, 2.55), kind="drawing",
        alt="A table of two columns. Without electrons one can still ask for the shape of a chain, the density of a liquid, the "
            "neighbours of a molecule and how fast it wanders. Electrons are needed for a bond that breaks, a colour, the energy to "
            "take an electron away and the charge that moves when two molecules meet.")
def fig(c):
    page(c, FULL, 2.55)
    t = grid_table(c, [["the shape of a long chain", "which bond breaks first"],
                       ["the density of a cold liquid", "the colour of a dye"],
                       ["the neighbours of a molecule in a liquid", "the work to pull one electron out"],
                       ["how fast a molecule wanders", "a charge that moves to a neighbour"],
                       ["how a molecule folds up", "a new substance"]],
                   ["balls and a curve are enough", "somebody must count electrons"], [6.5, 6.2], (0.38, 5.9), height=0.88)
    t.tint(col=1, color=HF)
