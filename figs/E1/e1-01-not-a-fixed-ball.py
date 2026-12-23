"""E1, Chapter 1, fig:soa-not-a-fixed-ball. Four moments of one ball: a marked molecule leaves it, and another one takes its place."""

from _e1 import page, surfactant, water
from _e1_01 import STRUT, polar
from _e1_tails import ball

from chb.figlib import FULL, figure

N, LONG, R, CORE = 12, 0.82, 0.14, 0.1
MARK = "#B45309"
PLACE = 1                                    # the place of the marked molecule in the ring


@figure("e1-01-not-a-fixed-ball", size=(FULL, 1.75), kind="particles",
        alt="Four pictures of a ball of twelve surfactant molecules. One molecule has a brown head. First it is in the ball. Then it sticks half out. "
            "Then it is alone in the water, and its place is empty. Last, a blue molecule has its place, and the brown one is far away.")
def not_a_fixed_ball(c):
    page(c, FULL, 1.75)
    a = 90 + 360 * PLACE / N
    q = CORE + LONG + 0.9 * R
    for k, words in enumerate(("it is in", "it leaves", "it is out", "another has its place")):
        x = 1.75 + 3.33 * k
        p = (x + 0.1, 2.3)
        water(c, x - 1.6, 0.75, x + 1.6, 4.35, skin=False)
        ball(c, p, N, length=LONG, r=R, core=CORE, miss=(PLACE,) if k < 3 else ())
        if k < 2:
            surfactant(c, polar(p, a, q + 0.42 * k), a + 180, -1, LONG * 0.75, R, bend=8, colour=MARK)
        else:
            at, turn = ((x - 1.1, 3.95), -10) if k == 2 else ((x + 1.3, 1.0), 175)
            surfactant(c, at, turn, -1, LONG * 0.75, R, bend=25, colour=MARK)
        c.text((x, 0.35), STRUT + words)
