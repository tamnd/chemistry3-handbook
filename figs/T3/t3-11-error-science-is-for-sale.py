"""T3, Chapter 11, fig:fpr-wrong-science. One invented table and two lines: the carton wins to the shop, the bottle wins with the end."""

from _t3 import GREY, MASS, page, says, words
from _t3_11 import PAPER, bar

from chb.figlib import figure

GLASS, CARTON = (30, 25, 8), (45, 5, 20)
assert sum(CARTON[:2]) < sum(GLASS[:2]) and sum(CARTON) > sum(GLASS)


@figure("t3-11-error-science-is-for-sale", size=(5.3, 2.8), kind="graph", aspect="auto",
        alt="Two small graphs. Account A, from cradle to shop: glass bottle 55 grams, carton 50 grams, the carton is ahead. Account B, from cradle to the end: glass bottle 63, carton 70, the glass bottle is ahead. The last pieces of the bars in B are hatched: the end.")
def fig(c):
    page(c, 5.3, 2.8)
    k = 4.1 / 70
    for x, title, n in ((0.3, ["Account A", "from cradle to shop"], 2), (7.0, ["Account B", "from cradle to the end"], 3)):
        words(c, x + 1.6, 6.45, title, pos="right")
        for y, name, parts, ink in ((4.4, "glass", GLASS, MASS), (2.9, "carton", CARTON, PAPER)):
            words(c, x + 1.45, y + 0.4, name, pos="left")
            bar(c, x + 1.6, y, sum(parts[:2]) * k, 0.8, ink)
            if n == 3:
                bar(c, x + 1.6 + sum(parts[:2]) * k, y, parts[2] * k, 0.8, ink, hatch=True, k=0.85)
            words(c, x + 1.6 + sum(parts[:n]) * k + 0.1, y + 0.4, str(sum(parts[:n])), pos="right")
        c.segment((x + 1.6, 2.6), (x + 1.6, 5.5), color=GREY, width=1.0)
        words(c, x + 1.6, 1.95, ["the carton is ahead", "the bottle is ahead"][n - 2], pos="right")
    says(c, 13.2, 0.4, "invented table, in g CO$_2$e for one litre")
