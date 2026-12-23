"""S14, Chapter 7, fig:rng-jumping. What the double arrow does not mean, and what it means."""

from _s14 import page
from _s14_06 import strike, tick
from _s14_07 import GREEN, RED, both_ways, ring

from chb.figlib import FULL, figure, tint


@figure("s14-07-misconception-jumping", size=(FULL, 2.0), kind="structure",
        alt="Two boxes. Left, with a red cross: two drawings of the ring with one arrow there and one arrow back, and the words first this, then that. "
            "Right, with a green tick: the same two drawings with an arrow with two tips between them, below them one ring with a circle, and "
            "the words two drawings, one molecule.")
def meaning(c):
    page(c, FULL, 2.0)
    for x0, colour in ((0.1, RED), (6.83, GREEN)):
        c.rounded_rect(x0, 0.1, x0 + 6.5, 5.0, 0.15, color=colour, width=1.6, fill=tint(colour, 0.95))
    strike(c, 0.65, 4.45, 0.22)
    tick(c, 7.38, 4.45, 0.24)
    ring(c, (1.75, 2.75), 0.95, double="a")
    ring(c, (4.95, 2.75), 0.95, double="b")
    c.arrow((2.9, 2.95), (3.8, 2.95), width=1.3)
    c.arrow((3.8, 2.55), (2.9, 2.55), width=1.3)
    c.text((3.35, 0.6), "first this one, then that one", size="small", color=RED)
    ring(c, (8.75, 3.6), 0.75, double="a")
    ring(c, (11.45, 3.6), 0.75, double="b")
    both_ways(c, (9.65, 3.6), (10.55, 3.6), width=1.3)
    c.path([(8.0, 2.75), (8.0, 2.58), (12.2, 2.58), (12.2, 2.75)], color="muted", width=0.9)
    ring(c, (10.1, 1.72), 0.62, circle=True)
    c.text((10.1, 0.6), "two drawings, one molecule", size="small", color=GREEN)
