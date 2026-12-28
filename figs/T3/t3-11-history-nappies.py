"""T3, Chapter 11, fig:fpr-history. Nappies in the report of 2008: one kind thrown away, the other kind washed in three ways."""

from _t3 import GREY, MASS, page, says, words
from _t3_11 import NAPPIES, PAPER, bar

from chb.figlib import figure

NAMES = ("thrown away", ["cloth, washed as people", "did on the average"], ["cloth, with all", "good habits together"], ["cloth, washed at 90 °C,", "always in the dryer"])


@figure("t3-11-history-nappies", size=(5.3, 2.9), kind="graph", aspect="auto",
        alt="Four lying bars for the first two and a half years of a child, in kilograms of carbon dioxide equivalent. Thrown away 550. Cloth, washed as people did on the average, 570. Cloth with all good habits together 342. Cloth washed at 90 degrees and always dried in the dryer 998. A dashed line goes down from the first bar.")
def fig(c):
    page(c, 5.3, 2.9)
    x0, k = 5.0, 6.4 / 1000
    for i, (name, v) in enumerate(zip(NAMES, NAPPIES.values())):
        y = 5.9 - 1.3 * i
        bar(c, x0, y, v * k, 0.7, PAPER if i else MASS, hatch=bool(i))
        words(c, x0 - 0.2, y + 0.35, name, pos="left")
        words(c, x0 + v * k + 0.15, y + 0.35, f"{v:.0f}", pos="right")
    c.segment((x0 + 550 * k, 5.9), (x0 + 550 * k, 1.6), width=1.0, dash="dashed")
    c.segment((x0, 1.6), (x0, 7.0), color=GREY, width=1.0)
    words(c, x0, 1.1, "kg CO$_2$e for the first 2.5 years of a child", pos="right")
    says(c, 13.2, 0.4, "modelled in a report of 2008")
