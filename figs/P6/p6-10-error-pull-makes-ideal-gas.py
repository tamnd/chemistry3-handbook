"""P6, Chapter 10, fig:vir-error. The wrong idea and the count at 409 K."""

from _p6_10 import (BACK, ENERGY, FACTOR, FULL, GREY, SMALL, WELL, arrow, ball, cos, f_well, graph, log, page, places, rect, sin,
                    tint, words)

from chb.figlib import figure


@figure("p6-10-error-pull-makes-ideal-gas", size=(FULL, 2.6), kind="drawing",
        alt="Left, crossed out: a box with atoms far apart that fly straight on, and the words no force. Right: the count of "
            "the valley with straight walls at 409 kelvin, with a grey hole and a coloured hill of the same area.")
def fig(c):
    page(c, FULL, 2.6)
    words(c, 3.0, 6.1, "wrong: no force at 409 K", color=ENERGY)
    rect(c, 0.7, 1.2, 5.3, 5.5, width=1.1)
    for i, (x, y) in enumerate(places(12, 9, 1.2, 1.7, 4.4, 5.0, 1.0)):
        ball(c, x, y, 0.17)
        arrow(c, (x + 0.2 * cos(i * 2.2), y + 0.2 * sin(i * 2.2)), (x + 0.6 * cos(i * 2.2), y + 0.6 * sin(i * 2.2)), color=GREY)
    for s in (-1, 1):
        c.segment((0.7, 3.35 - 2.15 * s), (5.3, 3.35 + 2.15 * s), color=ENERGY, width=1.3)
    words(c, 3.0, 0.65, "atoms that feel nothing")
    t = WELL[2] / log(1 + 1 / (WELL[1] ** 3 - 1))
    assert round(t) == 409
    f = graph(c, (7.4, 1.6, 12.9, 5.4), (0, 0.7), (-0.11, 0.09), (), (), "", "")
    d, lam, _ = WELL
    c.path([f(0, 0), *(f(r, -r * r) for r in (d * i / 40 for i in range(41))), f(d, 0)], closed=True, color=None, fill=tint(GREY, 0.78), layer=BACK)
    for i in range(1, 16):
        c.segment(f(d * i / 16, 0), f(d * i / 16, -((d * i / 16) ** 2)), color=GREY, width=0.5, layer=BACK)
    edge = [f(r, f_well(r, t) * r * r) for r in (d + (lam * d - d) * i / 40 for i in range(41)) if r < lam * d]
    c.path([f(d, 0), *edge, f(lam * d, 0)], closed=True, color=None, fill=tint(FACTOR, 0.72), layer=BACK)
    c.segment(f(0, 0), f(0.7, 0), width=0.9)
    c.path([*(f(r, -r * r) for r in (d * i / 40 for i in range(41))), *edge, f(lam * d, 0), f(0.7, 0)], color=FACTOR, width=1.8)
    words(c, 10.15, 6.1, "right: two equal areas")
    words(c, *f(0.33, -0.06), "hole", pos="right", color=GREY)
    words(c, *f(0.55, 0.05), "hill", pos="right", color=FACTOR)
    words(c, 10.15, 1.15, "distance $r$", size=SMALL)
    words(c, 10.15, 0.65, "hole less hill is zero")
