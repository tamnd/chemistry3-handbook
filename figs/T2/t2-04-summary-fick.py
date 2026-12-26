"""T2, Chapter 4, fig:mfx-summary-fick. The chapter in four pictures: the straight line in the film, the drift, the shells round a drop and the jump at a boundary."""

from _t2 import BACK, GREY, MOLECULES, MOMENTUM, STILL, WATER, flux, hatch, page, words
from _t2_04 import ROOM, drop, math, rect

from chb.figlib import FULL, figure


@figure("t2-04-summary-fick", size=(FULL, 3.4), kind="three-views",
        alt="Four panels. The film: a straight line falls through a still layer. The drift: one arrow of the walk and one of the "
            "stream. The ball: a drop with two shells and arrows outwards. The jump: a line that has a step at the boundary of air "
            "and water.")
def views(c):
    page(c, FULL, 3.4)
    for k, name in enumerate(("the film", "the drift", "the ball", "the jump")):
        words(c, 3.45 + 6.6 * (k % 2), 8.15 if k < 2 else 3.95, name)
    hatch(c, 2.0, 5.1, 4.9, 6.0)
    c.segment((2.0, 5.1), (2.0, 7.7), color=STILL, width=0.9)
    c.segment((4.9, 5.1), (4.9, 7.7), color=STILL, width=0.9)
    c.path([(0.9, 7.45), (2.0, 7.45), (4.9, 6.35), (6.0, 6.35)], color=MOLECULES, width=2.0)
    c.text((3.45, 4.95), r"$J = D\,\Delta c/\delta$", pos="below", gap=2)
    rect(c, 8.6, 5.1, 11.5, 5.6, colour=None, fill=WATER, k=0.6, width=0, layer=BACK)
    c.path([(8.6, 7.8), (8.6, 5.1), (11.5, 5.1), (11.5, 7.8)], color=GREY, width=1.3)
    c.arrow((9.4, 5.75), (9.4, 7.4), color=MOLECULES, width=2.0)
    c.arrow((10.6, 5.75), (10.6, 6.6), color=MOMENTUM, width=2.0)
    words(c, 8.4, 6.5, "walks", pos="left", colour=MOLECULES)
    words(c, 11.7, 6.2, "carried", pos="right", colour=MOMENTUM)
    c.text((10.05, 4.95), r"$J = -D\,\mathrm{d}c/\mathrm{d}x + c\,u$", pos="below", gap=2)
    m = (3.45, 2.3)
    drop(c, *m, 0.4)
    for r in (0.75, 1.2):
        c.circle(m, r, color=GREY, width=0.8, dash="dashed")
    for i in range(8):
        a = math.pi * (i + 0.5) / 4
        flux(c, (m[0] + 0.45 * math.cos(a), m[1] + 0.45 * math.sin(a)), (m[0] + 1.4 * math.cos(a), m[1] + 1.4 * math.sin(a)), "molecules", width=0.9)
    c.text((3.45, 0.75), r"$d^2 = d_0^2 - b\,t$", pos="below", gap=2)
    rect(c, 7.8, 0.95, 10.05, 3.5, colour=None, fill=ROOM, k=0.9, width=0, layer=BACK)
    rect(c, 10.05, 0.95, 12.3, 3.5, colour=None, fill=WATER, k=0.75, width=0, layer=BACK)
    c.path([(7.8, 3.1), (10.05, 2.7)], color=MOLECULES, width=2.0)
    c.path([(10.05, 1.8), (12.3, 1.3)], color=MOLECULES, width=2.0)
    c.segment((10.05, 2.7), (10.05, 1.8), color=MOLECULES, width=1.0, dash="dashed")
    words(c, 8.9, 1.3, "air", colour=ROOM)
    words(c, 11.2, 3.1, "water", colour=WATER)
    c.text((10.05, 0.75), r"$c_\mathrm{water} = s\,c_\mathrm{air}$", pos="below", gap=2)
