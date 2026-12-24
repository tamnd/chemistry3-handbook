"""P7, Chapter 1, fig:mob-summary-map. From the reading of a meter to one kind of ion."""

from _p7 import STRUT, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-01-summary-map", size=(FULL, 3.5), kind="story",
        alt="A column of five boxes: resistance, conductivity, molar conductivity, its limit in endless water, one kind of ion. The "
            "words beside the arrows: divide out the box, the amount, the crowd, the partner. From the last box four arrows go down "
            "to: its speed, its size with its water, how fast it spreads, its share of the current.")
def summary(c):
    page(c, FULL, 3.5)
    x = 6.73
    column = [box(c, x, 8.35 - 1.5 * k, 3.5, 0.95, lines, strong=k == 4) for k, lines in enumerate((
        ["resistance", "$R$"], ["conductivity", r"$\kappa$"], ["of one mole", r"$\Lambda$"], ["in endless water", r"$\Lambda^\circ$"],
        ["one kind of ion", r"$\lambda^\circ$"]))]
    for k, words in enumerate(("without the box", "without the amount", "without the crowd", "without the partner")):
        link(c, column[k], column[k + 1])
        c.text((x + 0.2, 8.35 - 1.5 * k - 0.75), STRUT + words, pos="right", gap=0)
    sides = ((1.63, 0.6, ["its speed", "$u$"]), (5.03, 0.6, ["its size with water", "$r$"]), (8.43, 0.6, ["how fast it spreads", "$D$"]),
             (11.83, 0.6, ["its share", "$t$"]))
    for sx, sy, lines in sides:
        link(c, column[4], box(c, sx, sy, 3.2, 0.95, lines))
