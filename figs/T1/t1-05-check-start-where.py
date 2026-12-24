"""T1, Chapter 5, Section 3, check question. Three loops with the numbers that are known."""

from _t1 import page, words
from _t1_02 import card
from _t1_05 import loop

from chb.figlib import FULL, figure

H = 3.55
KNOWN = {"A": [["fresh feed: 100 mol,", "2 percent of it inert"], ["purge: 20 percent", "of it inert"]],
         "B": [["into the reactor:", "300 mol"], ["one pass uses", "25 percent"]],
         "C": [["fresh feed: 80 mol", ""], ["recycle: 240 mol", ""]]}


@figure("t1-05-check-start-where", size=(FULL, H), kind="drawing",
        alt="Three panels with the same loop. A: known are the fresh feed, 100 mol with 2 percent of an inert gas, and the share of the inert gas in the purge, 20 percent. B: known are the 300 mol that enter the reactor and the share of one pass, 25 percent. C: known are the fresh feed, 80 mol, and the recycle, 240 mol.")
def way(c):
    page(c, FULL, H)
    for k, (name, facts) in enumerate(KNOWN.items()):
        y0 = 6.1 - 2.98 * k
        card(c, 0.1, y0, 13.35, y0 + 2.83)
        words(c, 0.5, y0 + 2.45, name, size="large")
        loop(c, y0 + 1.05, up=1.05, down=0.45, numbers=(), names=False, thin=True, h=0.7, w=1.15, boxes=("react", "part"),
             x={"in": 0.4, "mix": 1.7, "react": 3.2, "part": 5.2, "split": 6.7, "out": 7.9})
        for j, lines in enumerate(facts):
            words(c, 8.5, y0 + 2.05 - 1.2 * j, [t for t in lines if t], pos="right")
