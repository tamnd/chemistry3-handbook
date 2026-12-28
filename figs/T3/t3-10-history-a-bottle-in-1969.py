"""T3, Chapter 10, fig:lca-history. The first questions about a pack."""

from _t3 import GREY, MASS, WATER, page, tint, words

from chb.figlib import figure


@figure("t3-10-history-a-bottle-in-1969", size=(5.3, 3.0), kind="story",
        alt="A bottle and a can with a question between them: 1969, a firm that sells drinks asks which pack takes less from the earth. Then a line of dates: 1963 a first count of energy for chemicals, 1970 to 1975 about 15 such accounts in the United States, 1991 eleven states warn of such results in advertisements, 1997 the first international standard.")
def fig(c):
    page(c, 5.3, 3.0)
    c.polygon([(1.1, 3.6), (2.1, 3.6), (2.1, 5.5), (1.8, 6.1), (1.8, 6.9), (1.4, 6.9), (1.4, 6.1), (1.1, 5.5)], fill=tint(WATER, 0.8), color=WATER, width=1.3)
    c.rounded_rect(3.2, 3.6, 4.2, 5.4, 0.1, fill=tint(GREY, 0.75), color=GREY, width=1.3)
    c.segment((3.2, 5.2), (4.2, 5.2), color=GREY, width=0.9)
    words(c, 9.0, 5.6, ["1969. A firm that sells drinks asks:", "which of these takes less from the earth,", "from the first raw material to the bin?"], line=0.55)
    c.segment((0.6, 2.2), (12.9, 2.2), width=1.3)
    for x, y, t in ((1.5, 1963, ["energy for", "chemicals"]), (4.6, 1972, ["about 15 accounts", "in six years"]), (8.4, 1991, ["eleven states warn", "of such claims"]), (11.7, 1997, ["the first", "world standard"])):
        c.circle((x, 2.2), 0.1, fill="ink", color="ink", width=0.5)
        words(c, x, 2.65, str(y) if y != 1972 else "1970 to 1975")
        words(c, x, 1.35, t)
