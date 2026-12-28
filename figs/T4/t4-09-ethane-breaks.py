"""T4, Chapter 9, fig:crk-ethane-breaks. The bond between the two carbon atoms of ethane breaks evenly."""

from _t4_09 import FEED, FULL, GREY, figure, molecules, page, says, step, words

H = 1.95


@figure("t4-09-ethane-breaks", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left, ethane with a bond of 377 kilojoules per mole between its two carbon atoms and two half-arrows that start at this bond. "
            "Right, two methyl radicals with one single electron each.")
def views(c):
    page(c, FULL, H)
    m = step("ethane-breaks-evenly")
    d = molecules.state(c, m, 1, (2.0, 2.6), bond=1.8, letters="all")
    words(c, (d.at[0][0] + d.at[1][0]) / 2, 1.55, "377 kJ/mol", colour=FEED)
    words(c, (d.at[0][0] + d.at[1][0]) / 2, 4.2, "ethane")
    c.path([(6.0, 2.6), (7.5, 2.6)], color="ink", width=0.9, arrow="->")
    words(c, 6.75, 3.05, "heat")
    d = molecules.state(c, m, 2, (9.3, 2.6), bond=1.5, letters="all")
    words(c, (d.at[0][0] + d.at[1][0]) / 2, 4.2, "two methyl radicals")
    words(c, (d.at[0][0] + d.at[1][0]) / 2, 1.55, "one electron each", colour=GREY)
    says(c, 13.2, 0.35, "measured at 25 °C")
