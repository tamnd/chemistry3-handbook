"""T4, Chapter 14, fig:rtk-law-after-accident. Three laws and the accidents before them."""

from _t4_14 import BACK, FULL, MARK, RIGHT, WRONG, figure, layer, page, rect, tint, words


@figure("t4-14-law-after-accident", size=(FULL, 2.45), kind="drawing",
        alt="A line of years from 1970 to 2020. Flixborough 1974 and Seveso 1976 stand before the directive of the European Community of 1982. Bhopal 1984 and Institute 1985 stand before the right-to-know act of the United States of 1986. West 2013 stands before a law of Texas of 2015.")
def views(c):
    page(c, FULL, 2.45)

    def at(y):
        return 0.8 + 12.0 * (y - 1970) / 50

    c.segment((at(1970), 3.0), (at(2020), 3.0), color="ink", width=1.2)
    for y in range(1970, 2021, 10):
        c.segment((at(y), 3.0), (at(y), 2.86), color="ink", width=1.0)
        words(c, at(y), 2.58, str(y), colour="mutedtext")
    for y, name, high, pos in ((1974, "Flixborough 1974", 4.6, "center"), (1976, "Seveso 1976", 4.0, "right"), (1984, "Bhopal 1984", 4.6, "center"), (1985, "Institute 1985", 4.0, "right"), (2013, "West 2013", 4.6, "center")):
        c.circle((at(y), 3.0), 0.12, color=WRONG, width=1.0, fill=tint(WRONG, 0.4), layer=MARK)
        c.segment((at(y), 3.12), (at(y), high - (0.2 if pos == "center" else 0.0)), color=WRONG, width=0.8)
        words(c, at(y), high, name, pos=pos, colour=WRONG)
    for y, lines, x in ((1982, ["1982: directive", "of the European", "Community"], 3.55), (1986, ["1986: right-to-know", "act of the", "United States"], 6.5), (2015, ["2015: law", "of Texas on", "storage"], 11.6)):
        rect(c, at(y) - 0.12, 2.88, at(y) + 0.12, 3.12, colour=RIGHT, fill=RIGHT, k=0.4, layer=MARK)
        c.segment((at(y), 2.86), (x, 1.75), color=RIGHT, width=0.8, layer=BACK)
        words(c, x, 1.15, lines, colour=RIGHT)
    words(c, at(1970), 5.5, "the accidents", pos="right", colour=WRONG, gap=0)
    words(c, at(1970), 0.3, "the laws", pos="right", colour=RIGHT, gap=0)
