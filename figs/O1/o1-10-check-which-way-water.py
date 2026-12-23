"""O1, Chapter 10, fig:alk-check-water. Three alkenes and three wanted alcohols."""

from _o1_10 import GREY, mid, page, way, words

from chb.figlib import FULL, figure

H = 2.6
LINES = [("2-methylpropene", "2-methylpropan-2-ol", "2-methylpropan-2-ol"), ("2-methylpropene", "2-methylpropan-1-ol", "2-methylpropan-1-ol"),
         ("2e-but-2-ene", "butan-2-ol", "butan-2-ol")]


@figure("o1-10-check-which-way-water", size=(FULL, H), kind="drawing",
        alt="Three lines, each with an alkene, an arrow with a question mark and an alcohol: 2-methylpropene to 2-methylpropan-2-ol, 2-methylpropene to 2-methylpropan-1-ol, "
            "and (E)-but-2-ene to butan-2-ol.")
def check(c):
    page(c, FULL, H)
    for k, (left, right, name) in enumerate(LINES):
        y = 5.5 - 2.15 * k
        words(c, 0.5, y, str(k + 1), GREY)
        mid(c, left, 2.8, y, bond=0.66)
        way(c, 4.8, y, 1.4)
        words(c, 5.5, y + 0.35, "?")
        mid(c, right, 8.2, y, bond=0.66)
        words(c, 9.9, y, name, pos="right")
