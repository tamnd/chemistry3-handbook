"""T1, Chapter 11, Section 1. Two loops with one arrow in common, and what a cut opens at three places."""

from _t1 import ROUND, arrow, page, words
from _t1_11 import NH3, REACT, RED, block, scissors

from chb.figlib import FULL, figure

H = 2.7
LEFT, RIGHT = {"b", "c", "a"}, {"b", "d", "e"}
assert LEFT & RIGHT == {"b"}


@figure("t1-11-two-loops-that-share", size=(FULL, H), kind="drawing",
        alt="Four boxes. A thick arrow b runs down from box 1 to box 2 in the middle. From box 2 one way goes left through box 3 back to box 1, with the arrows c and a. The other way goes right through box 4 back to box 1, with the arrows d and e. A pair of scissors stands at b. Beside it: left loop a, b, c; right loop b, d, e; b stands in both lists.")
def way(c):
    page(c, FULL, H)
    x, top, low, mid = 5.1, 5.5, 1.7, 3.6
    block(c, x, top, "1", 1.0, 0.8)
    block(c, x, low, "2", 1.0, 0.8)
    block(c, 1.9, mid, "3", 1.0, 0.8)
    block(c, 8.3, mid, "4", 1.0, 0.8)
    arrow(c, [(x, top - 0.4), (x, low + 0.4)], width=2.4)
    for k, n, m, ink in ((-1, "c", "a", REACT), (1, "d", "e", ROUND)):
        far = x + 3.2 * k
        arrow(c, [(x + 0.5 * k, low), (far, low), (far, mid - 0.4)], colour=ink, width=1.5)
        arrow(c, [(far, mid + 0.4), (far, top), (x + 0.5 * k, top)], colour=ink, width=1.5)
        words(c, x + 1.9 * k, low - 0.35, n, colour=ink)
        words(c, x + 1.9 * k, top + 0.35, m, colour=ink)
    words(c, x - 0.3, mid + 0.85, "b")
    scissors(c, x, mid, 180)
    words(c, 9.75, 4.95, "left loop: a, b, c", pos="right", gap=0, colour=REACT)
    words(c, 9.75, 4.4, "right loop: b, d, e", pos="right", gap=0, colour=ROUND)
    words(c, 9.75, 3.45, "b is in both lists,", pos="right", gap=0, colour=RED)
    words(c, 9.75, 3.05, "so cut at b", pos="right", gap=0, colour=RED)
    words(c, 9.75, 2.1, ["A cut at a opens", "the left loop only."], pos="right", gap=0, colour=NH3)
