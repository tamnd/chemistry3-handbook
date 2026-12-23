"""P3, Chapter 2, fig:acc-check-fall. A waterfall of 50 m with a thermometer above and below."""

from _p3 import GREY, STRUT, page, tint
from _p3_01 import display
from _p3_02 import WATER

from chb.figlib import WIDE, figure

W, H = WIDE, 2.3


@figure("p3-02-check-fall-of-water", size=(W, H), kind="drawing",
        alt="A river falls over a cliff that is 50 metres high into a pool. One thermometer is in the river above the fall and one in the pool below. Both displays show a question mark.")
def fall(c):
    page(c, W, H)
    rock = [(0.2, 0.3), (0.2, 4.0), (3.6, 4.0), (3.9, 3.7), (4.0, 0.9), (10.4, 0.9), (10.4, 0.3)]
    c.polygon(rock, fill=tint(GREY, 0.7), color=GREY, width=1.0)
    c.path([(0.2, 4.45), (3.6, 4.45), (4.3, 4.1), (4.65, 3.0), (4.75, 1.4), (10.4, 1.4), (10.4, 0.9), (3.98, 0.9), (3.88, 3.72), (3.6, 4.0), (0.2, 4.0)], color=None, fill=tint(WATER, 0.6), closed=True)
    c.path([(0.2, 4.45), (3.6, 4.45), (4.3, 4.1), (4.65, 3.0), (4.75, 1.4), (10.4, 1.4)], color=WATER, width=1.4)
    for dx, y, r in ((0.55, 1.5, 0.12), (0.85, 1.55, 0.09), (0.7, 1.75, 0.08)):
        c.circle((4.3 + dx, y), r, color=WATER, width=0.7, fill="white", n=20)
    c.arrow((4.3, 3.4), (4.38, 2.2), color="white", width=1.6)
    c.arrow((5.7, 2.7), (5.7, 4.45), color="ink", width=0.9)
    c.arrow((5.7, 2.7), (5.7, 1.45), color="ink", width=0.9)
    c.segment((4.5, 4.45), (6.0, 4.45), color="muted", width=0.6, dash="dashed")
    c.text((5.9, 2.9), STRUT + "50 m", pos="right", gap=0)
    display(c, 1.8, 5.35, "? °C", w=1.6)
    c.segment((1.8, 5.04), (1.8, 4.2), color="muted", width=2.0)
    display(c, 9.2, 2.6, "? °C", w=1.6)
    c.segment((9.2, 2.29), (9.2, 1.15), color="muted", width=2.0)
