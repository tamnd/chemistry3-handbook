"""T1, Chapter 11, Section 4. A made-up plant with a bent line: the jump lands too far, and a second one repairs it."""

from _t1 import page, words
from _t1_05 import curve, plot
from _t1_11 import REACT, RED, ROUND, stairs

from chb.figlib import FULL, figure

H = 3.6


def g(r):
    """The toy: 24 percent react, less half the share of argon. The argon in front of the reactor is held at its last value, 40 mol."""
    return 0.975 * (1 - (0.24 - 0.5 * 40 / (139 + r))) * (99 + r)


def jump(x0):
    x1 = g(x0)
    q = (g(x1) - x1) / (x1 - x0)
    return x1 + (g(x1) - x1) / (1 - q)


ONE = jump(0.0)
TWO = jump(ONE)
lo, hi = 300.0, 400.0
for _ in range(60):
    lo, hi = ((lo + hi) / 2, hi) if g((lo + hi) / 2) > (lo + hi) / 2 else (lo, (lo + hi) / 2)
assert [round(v, 1) for v in (g(0), g(g(0)), ONE, g(ONE), g(g(ONE)), TWO, lo)] == [87.2, 154.1, 372.5, 367.4, 363.6, 352.4, 352.4]


@figure("t1-11-jump-that-misses", size=(FULL, H), kind="graph",
        alt="Two panels. On the left the whole picture: the plant's line is slightly bent, and the dashed line through the first two points crosses the line of equal numbers at 372.5 mol, to the right of the true end at 352.4 mol. On the right the last part, enlarged: from 372.5 two rounds go down to 367.4 and 363.6, and a second jump lands at 352.4 mol.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.2, 6.9, 6.9), (0, 420), (0, 420), (0, 100, 200, 300, 400), (0, 100, 200, 300, 400), "guess, mol", "comes back, mol")
    c.path([at(0, 0), at(420, 420)], color="muted", width=1.5)
    curve(c, at, g, 0, 420, colour=REACT, width=2.0)
    stairs(c, at, g, 0.0, 2, ROUND, 1.2)
    c.path([at(0, g(0)), at(ONE, ONE)], color=RED, width=1.5, dash="dashed")
    c.circle(at(ONE, ONE), 0.11, color=RED, fill="white", width=1.5)
    words(c, *at(228, 30), ["the first jump", "lands at 372.5"], colour=RED, pos="right", gap=0)
    c.arrow(at(352, 78), at(ONE - 1, ONE - 22), color=RED, width=0.9)
    words(c, *at(20, 385), "the plant's line", pos="right", gap=0, colour=REACT)
    words(c, *at(20, 345), "is a little bent", pos="right", gap=0, colour=REACT)
    # the end, enlarged
    bt = plot(c, (8.45, 1.2, 13.0, 6.9), (346, 376), (346, 376), (350, 360, 370), (350, 360, 370), "the last part, enlarged", side=8.0)
    c.path([bt(346, 346), bt(376, 376)], color="muted", width=1.5)
    curve(c, bt, g, 346, 376, colour=REACT, width=2.0)
    x1, x2 = g(ONE), g(g(ONE))
    c.path([bt(ONE, ONE), bt(ONE, x1), bt(x1, x1), bt(x1, x2)], color=ROUND, width=1.5)
    c.path([bt(ONE, x1), bt(TWO, TWO)], color=RED, width=1.4, dash="dashed")
    c.circle(bt(ONE, ONE), 0.11, color=RED, fill="white", width=1.5)
    c.circle(bt(TWO, TWO), 0.12, color=RED, fill=RED)
    words(c, *bt(361, 374.6), ["1st jump, 372.5"], colour=RED)
    words(c, *bt(357.5, 350), ["2nd jump,", "352.4"], pos="right", gap=0, colour=RED)
    words(c, *bt(367.4, 361.2), "two rounds", pos="right", gap=0, colour=ROUND)
