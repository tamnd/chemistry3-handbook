"""P3, Chapter 13, fig:sqz-argon-in-the-loop. A loop with an inlet, an outlet for ammonia and a small exit."""

from _p3_13 import AMMO, ARGON, ROSE, SKY, page, words
from _p3_ideas import box

from chb.figlib import FULL, figure

COLOURS = "real"
assert abs(100 * 0.003 - 3 * 0.10) < 1e-9


@figure("p3-13-argon-in-the-loop", size=(FULL, 2.9), kind="drawing",
        alt="A loop of pipes. Fresh gas comes in with 0.3 percent argon. In the hot tube a part of it becomes ammonia, in the "
            "cold part the ammonia runs out as a liquid, and the rest goes round again. The gas in the loop has 10 percent "
            "argon. Three of each 100 parts leave through a small exit and carry the argon out.")
def argon_in_the_loop(c):
    page(c, FULL, 2.9)
    box(c, 5.0, 5.7, 3.0, 1.1, ["hot tube:", "ammonia forms"], ROSE)
    box(c, 10.6, 5.7, 3.0, 1.1, ["cold vessel:", "ammonia runs out"], SKY)
    c.path([(10.6, 5.1), (10.6, 2.5), (5.0, 2.5)], color="ink", width=2.0)
    c.arrow((5.0, 2.5), (5.0, 5.1), color="ink", width=2.0)
    c.arrow((6.55, 5.7), (9.05, 5.7), color="ink", width=2.0)
    words(c, (7.8, 3.75), "gas in the loop:", pos="above", gap=0)
    words(c, (7.8, 3.7), "10 percent argon", pos="below", color=ARGON, gap=0)
    c.arrow((0.6, 3.6), (4.9, 3.6), color="ink", width=1.6)
    words(c, (2.5, 3.65), "100 parts fresh gas", pos="above", gap=2)
    words(c, (2.5, 3.55), "0.3 percent argon", pos="below", color=ARGON, gap=2)
    c.arrow((12.1, 6.0), (13.2, 6.0), color=AMMO, width=1.6)
    c.text((12.65, 6.15), "$\\mathrm{NH_3}$", pos="above", color=AMMO, gap=2)
    c.arrow((7.8, 2.5), (7.8, 1.25), color=ARGON, width=1.4)
    words(c, (7.8, 1.1), "exit: 3 parts, 10 percent argon", pos="below", color=ARGON, gap=1)
