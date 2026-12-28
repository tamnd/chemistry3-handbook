"""T3, Chapter 11, fig:fpr-dryer-or-paper. A warm-air dryer in two countries, against two paper towels."""

from _t3 import GREY, MASS, page, says, words
from _t3_11 import HANDS, PAPER, WARM, graph

from chb.figlib import figure

MAKING = 100 / 350


@figure("t3-11-problem-dryer-or-paper", size=(5.3, 3.1), kind="graph", aspect="auto",
        alt="Grams of carbon dioxide equivalent for one pair of hands against the electricity factor from 0 to 1 kilogram for a kilowatt hour. A rising line for a warm-air dryer with 20.3 watt hours, starting at 0.3. A dashed level line at 15.5 for two paper towels. Marks at 0.177, United Kingdom, and at 0.70, Puerto Rico.")
def fig(c):
    page(c, 5.3, 3.1)
    f = graph(c, (1.5, 1.85, 12.6, 6.6), (0, 1), (0, 22), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 5, 10, 15, 20], "kg CO$_2$e for 1 kWh", "g CO$_2$e for one pair of hands")
    f.curve(((0, 1), (MAKING, MAKING + WARM)), color=MASS, width=1.9)
    f.curve(((0, 1), (HANDS["paper"],) * 2), color=PAPER, width=1.7, dash="dashed")
    words(c, *f(0.25, 17.0), "two paper towels", pos="right", colour=PAPER)
    words(c, *f(0.36, 4.6), "warm-air dryer, 20.3 Wh", pos="right", colour=MASS)
    for g, name in ((0.177, "United Kingdom"), (0.702, "Puerto Rico")):
        c.segment(tuple(f(g, 0)), tuple(f(g, 20.5)), color=GREY, width=1.0, dash="dotted")
        words(c, *f(g + 0.012, 1.0 if g > 0.5 else 12.6), name, pos="right")
        f.point(g, MAKING + WARM * g, r=2.8)
    says(c, 13.2, 0.3, "computed from a report of 2011 and two tables")
