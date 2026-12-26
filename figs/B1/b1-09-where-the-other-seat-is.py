"""B1, Chapter 9, fig:inh-other-place. A brake that fits with and without the substrate, and one that fits only beside a substrate."""

from _b1 import cross, page
from _b1_08 import letter, pane, say
from _b1_09 import BRAKE, seats, wedge
from chb.figlib import FULL, figure

R = 0.95


@figure("b1-09-where-the-other-seat-is", size=(FULL, 2.55), kind="drawing",
        alt="Four enzymes. a, one with an empty pocket and one with a substrate in it: both carry a brake at the back. b, one with a substrate in the pocket carries a brake at the back; one with an empty pocket has no "
            "place at the back, and the brake stays outside with a cross.")
def draw(c):
    page(c, FULL, 2.55)
    for k in range(2):
        x = 0.15 + 6.65 * k
        pane(c, x, 1.3, 6.45, 3.95)
        letter(c, x, 5.85, "ab"[k])
        say(c, (x + 0.45, 5.85), ("noncompetitive", "uncompetitive")[k], "right", "ink", gap=0)
        for j, full in enumerate((True, False)):
            q = (x + 1.65 + 3.15 * j, 3.4)
            if k and not full:
                seats(c, *q, R, 90)
                wedge(c, q[0], q[1] - 0.42, R, 90)
                cross(c, q[0] + 0.62, q[1] - 1.45, 0.17)
            else:
                seats(c, *q, R, 90, "S" if full else None, True)
            say(c, (q[0], 0.95), "pocket full" if full else "pocket empty", "center", "mutedtext")
        say(c, (x + 3.22, 0.35), ("the brake fits both", "it fits only beside a substrate")[k], "center", BRAKE)
