"""T3, Chapter 7, fig:cgr-borrow-and-give-back. The carbon of one tree over 80 years: growth, a board, a flame."""

from _t3 import page, says, words
from _t3_03 import Paper
from _t3_07 import YOUNG, math, tree

from chb.figlib import FULL, figure


@figure("t3-07-borrow-and-give-back", size=(FULL, 3.1), kind="graph",
        alt="Kilograms of carbon that are not in the air against years. The curve climbs to 250 at year 40, falls to 100 within "
            "some years after the tree is cut, stays at 100 while the board lasts, and drops to 0 at year 70 when the board is "
            "burned.")
def views(c):
    page(c, FULL, 3.1)
    f = Paper(c, (1.5, 12.8), (1.6, 7.0), (0, 85), (0, 300))
    f.bottom([0, 10, 20, 30, 40, 50, 60, 70, 80], "years")
    f.left([0, 100, 200, 300], "carbon that is not in the air, kg", grid=True)
    grow = [(t / 2, 250 * (1 / (1 + math.exp(-(t / 2 - 20) / 5)) - 1 / (1 + math.exp(4))) / (1 / (1 + math.exp(-4)) - 1 / (1 + math.exp(4)))) for t in range(81)]
    rot = [(40 + t / 2, 100 + 150 * math.exp(-t / 2 / 4)) for t in range(61)]
    c.path([f.at(*p) for p in grow], color=YOUNG, width=1.9)
    c.path([f.at(*p) for p in rot], color=YOUNG, width=1.9)
    c.path([f.at(70, rot[-1][1]), f.at(70, 0), f.at(85, 0)], color=YOUNG, width=1.9)
    words(c, f.at(9, 0)[0], f.at(0, 165)[1], ["it grows", "(take)"], colour=YOUNG)
    c.segment(f.at(40, 255), f.at(40, 285), width=0.7)
    words(c, f.at(40, 0)[0] + 0.15, f.at(0, 282)[1] - 0.08, "it is cut", pos="right")
    words(c, f.at(46, 0)[0] + 0.15, f.at(0, 180)[1], "the branches rot", pos="right")
    words(c, f.at(57, 0)[0], f.at(0, 60)[1], ["a board", "(keep)"], colour=YOUNG)
    words(c, f.at(70, 0)[0] + 0.15, f.at(0, 60)[1], ["it burns", "(give back)"], pos="right", colour=YOUNG)
    says(c, 12.8, 7.4, "invented tree")
