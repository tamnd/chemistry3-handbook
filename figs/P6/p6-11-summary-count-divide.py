"""P6, Chapter 11, fig:rdf-summary. The road from counting to the curve, and the second road over the waves."""

from _p6_11 import (ARGON, BACK, ENERGY, FACTOR, FULL, GREY, SMALL, WARM, WATER_S, WAY, arrow, ball, cos, page, rect, screen, sin,
                    tint, words)

from chb.figlib import figure


@figure("p6-11-summary-count-divide", size=(FULL, 3.0), kind="story",
        alt="Four pictures in a row joined by arrows: a ball with neighbours in a shell; the count over the number by chance; "
            "a curve with a peak and a valley; a sum over shells with an energy. Under them a second road: a wave goes "
            "through a cup, soft rings on a screen, and an arrow up to the same curve.")
def fig(c):
    page(c, FULL, 3.0)
    xs = (1.75, 5.05, 8.35, 11.65)
    for x in xs:
        rect(c, x - 1.35, 4.4, x + 1.35, 7.1, color=GREY, width=1.0, k=0)
        if x < 11:
            arrow(c, (x + 1.42, 5.75), (x + 1.92, 5.75), width=1.6)
    c.circle((1.75, 5.75), 1.15, color=FACTOR, width=1.0, fill=tint(FACTOR, 0.78), layer=BACK)
    c.circle((1.75, 5.75), 0.72, color=FACTOR, width=1.0, fill="white", layer=BACK)
    ball(c, 1.75, 5.75, 0.24, color=ENERGY)
    for a in (0.2, 1.3, 2.5, 3.6, 5.1):
        ball(c, 1.75 + 0.92 * cos(a), 5.75 + 0.92 * sin(a), 0.24)
    words(c, 5.05, 6.25, "counted: 5")
    c.segment((4.1, 5.8), (6.0, 5.8), width=1.4)
    words(c, 5.05, 5.3, "by chance: 2")
    def small(x0, y0, color=FACTOR):
        f = lambda x, v: (x0 + 2.3 * x / 1.1, y0 + 0.62 * v)
        c.path([f(0, 3.3), f(0, 0), f(1.1, 0)], color=GREY, width=0.9)
        c.segment(f(0, 1), f(1.1, 1), color=GREY, width=0.7, dash="dashed")
        c.path([f(x, v) for x, v in ARGON[::4] if x <= 1.1], color=color, width=1.7)
    small(7.2, 4.7)
    words(c, 11.65, 6.5, "neighbours,", size=SMALL)
    words(c, 11.65, 6.1, "energy,", size=SMALL)
    words(c, 11.65, 5.7, "mean force", size=SMALL)
    words(c, 11.65, 4.95, "$-kT\\ln g(r)$", color=ENERGY)
    for x, s in zip(xs, ("count in a shell", "divide", "read the curve", "add up")):
        words(c, x, 4.0, s)
    for i in range(5):
        c.segment((0.6 + 0.22 * i, 1.2), (0.6 + 0.22 * i, 2.8), color=WAY, width=1.1 if i % 2 == 0 else 0.5)
    c.path([(2.1, 2.8), (2.2, 1.2), (3.0, 1.2), (3.1, 2.8)], width=1.4)
    c.path([(2.13, 2.4), (2.2, 1.24), (3.0, 1.24), (3.07, 2.4)], closed=True, color=None, fill=tint(WAY, 0.75), layer=BACK)
    arrow(c, (3.35, 2.0), (4.0, 2.0), width=1.6)
    screen(c, 5.05, 2.0, 0.95, WATER_S[WARM], 75, n=30)
    arrow(c, (6.2, 2.2), (8.0, 3.6), width=1.6)
    words(c, 1.9, 0.55, "waves through a cup")
    words(c, 5.05, 0.55, "soft rings")
    words(c, 7.6, 2.5, "the same curve", pos="right")
