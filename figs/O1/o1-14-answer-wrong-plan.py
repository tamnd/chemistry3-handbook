"""O1, Chapter 14, fig:map-answer-plan. What each of the three plans gives, and how two of them are mended."""

from _o1_14 import RIGHT, WRONG, cross, hook, mol, page, way, words

from chb.figlib import FULL, figure

H = 3.55


def line(c, y, row, bond=0.72):
    x = 1.55
    for i, t in enumerate(row):
        if i % 2:
            way(c, x + 0.05, y, 1.45)
            words(c, x + 0.75, y + 0.36, t)
            x += 1.7
        else:
            x = mol(c, t, x, y, bond).box[2] + 0.12


@figure("o1-14-answer-wrong-plan", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five rows. A gives 2-methylpropene, and it cannot be mended. B gives 2-bromopropane and then "
            "2-methylpropanenitrile; mended with a radical at the beginning it gives 1-bromopropane and then butanenitrile. C "
            "gives nothing; mended with hydrogen chloride it gives 1-chlorobutane.")
def answer_plan(c):
    page(c, FULL, H)
    hbr, cn = "HBr", "CN$^-$"
    line(c, 8.05, ("2-bromo-2-methylpropane", cn, "2-methylpropene"))
    line(c, 6.3, ("propene", hbr, "2-bromopropane", cn, "2-methylpropanenitrile"))
    line(c, 4.65, ("propene", hbr, "1-bromopropane", cn, "butanenitrile"))
    words(c, 3.7, 4.2, "radical", RIGHT)
    line(c, 2.65, ("butan-1-ol", "Cl$^-$"))
    words(c, 6.6, 2.65, "nothing", WRONG, "right")
    line(c, 0.95, ("butan-1-ol", "HCl", "1-chlorobutane"))
    for y, k in ((8.05, "A"), (6.3, "B"), (2.65, "C")):
        words(c, 0.25, y, k, "accent", "right")
        cross(c, 0.95, y)
    for y in (4.65, 0.95):
        hook(c, 0.95, y)
    for y in (7.2, 3.6):
        c.segment((0.2, y), (13.2, y), color="light", width=0.8)
