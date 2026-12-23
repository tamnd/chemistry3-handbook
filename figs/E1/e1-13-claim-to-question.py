"""E1, Chapter 13, fig:cla-claim-to-question. From a claim over four boxes to yes or no."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, FRONT
from _e1_ideas import box

from chb.figlib import FULL, figure

PARTS = ((("what is measured?", "the weight that a hair holds"), 4.5), (("compared with what?", "the shampoo without X"), 3.3),
         (("in how many?", "40 people in each group"), 2.1), (("after what time?", "four weeks"), 0.9))


@figure("e1-13-claim-to-question", size=(FULL, 2.15), kind="graph",
        alt="Left the claim: X makes hair stronger. Four arrows go to four boxes. What is measured: the weight that a hair holds. Compared with what: the "
            "shampoo without X. In how many: 40 people in each group. After what time: four weeks. From these, arrows go to a last box: yes or no.")
def steps(c):
    page(c, FULL, 2.15)
    claim = box(c, 1.6, 2.7, 2.7, 1.3, ("``With X: makes", "hair stronger''"), colour=FRONT, strong=True)
    end = box(c, 12.0, 2.7, 2.4, 1.3, ("an answer:", "yes or no"), colour=BACK_SIDE, strong=True)
    for words, y in PARTS:
        box(c, 6.9, y, 5.1, 0.98, words, colour=CAN)
        for p, q in (((claim[0] + 1.4, 2.7), (4.28, y)), ((9.52, y), (end[0] - 1.27, 2.7))):
            c.arrow(p, q, width=0.9)
