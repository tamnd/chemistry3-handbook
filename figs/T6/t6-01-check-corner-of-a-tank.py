"""T6, Chapter 1, section 2, check question. Four places in a tank and one in the outlet."""

from _t6 import page, words
from _t6_01 import FULL, figure
from _vessels import tank

H = 2.35


@figure("t6-01-check-corner-of-a-tank", size=(FULL, H), kind="drawing",
        alt="A stirred tank with five letters. P is in the pipe of the feed. Q is in the liquid close under the feed, R at the bottom in the far corner, S beside the stirrer, T in the outlet pipe. All the liquid in the tank has one colour.")
def way(c):
    page(c, FULL, H)
    t = tank(c, 6.4, 0.5, w=4.4, h=3.6, reach=2.0, arrows=False, level=0.75)
    for n, x, y in (("P", 3.0, t["in"][1]), ("Q", 4.95, 2.75), ("R", 8.2, 0.85), ("S", 7.0, 1.7), ("T", 9.6, t["out"][1])):
        c.circle((x, y), 0.24, fill="#ffffff", color="ink", width=1.0)
        words(c, x, y - 0.01, n)
