"""E4, Chapter 5, Section 5.6: models on the basalt, the valley of the distance, the valley of pairs, the basalt that does not fit, and three stories for it."""

import math

# names
from _e4_ppm import (BACK, FULL, GREY, ONE, SIX, START, THREE, TWO, W, batch, bulk, curve, distance, dot, figure, kept, mark, over, page, pattern, plot, rich, says, tint, trail, words)
# end

STONE, OTHER = over("558-29-1", SIX), over("556-2-1", SIX)


def model(F, start=START):
    return {e: batch(F, e, start=start) for e in SIX}


def best(stone, start):
    """The share with the smallest distance, in steps of a hundredth of a percent."""
    return min((distance(model(k / 10000, start), stone), k / 10000) for k in range(20, 6001))


@figure("e4-05-model-on-the-basalt", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Pattern of six rare earths. Dots show basalt 558-29-1, from 36 for cerium to 16 for lutetium. Three lines with squares are models. The one for 3 percent lies above the dots, the one for 10 percent below, and the one for 7 percent goes through them.")
def fits(c):
    page(c, FULL, 2.9)
    at = pattern(c, (1.2, 1.2, 9.8, 6.4), (8, 70), (10, 20, 30, 50), elements=SIX)
    assert abs(distance(model(0.03), STONE) - 0.422) < 0.001 and abs(distance(model(0.10), STONE) - 0.269) < 0.001
    for F, colour, dy in ((0.03, TWO, 0.32), (0.07, ONE, 0.0), (0.10, THREE, -0.25)):
        m = model(F)
        trail(c, at, m, colour, sign=mark, width=1.8)
        words(c, 10.0, at("Lu", m["Lu"])[1] + dy, rf"{100 * F:.0f}\,\% melted", pos="right", colour=colour)
    for e in SIX:
        dot(c, *at(e, STONE[e]), "ink", r=0.12)
    words(c, at("Nd", 1)[0] + 0.3, at("Nd", 15)[1], "dots: the basalt", pos="right")
    says(c, W - 0.2, 0.3, "measured dots, computed models")


@figure("e4-05-misfit-against-share", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The distance between model and basalt in percent against the melted share up to 15 percent. It falls from 42 at 3 percent to a lowest value of 15 near 7 percent and rises again to 52. A band shows the shares from 5 to 9 percent.")
def misfit(c):
    page(c, FULL, 2.6)
    at = plot(c, (1.4, 1.25, 11.8, 5.6), (0, 15), (0, 60), (0, 5, 10, 15), (0, 20, 40, 60), "melted share in percent", "distance in percent")
    (x0, y0), (x1, y1) = at(5, 0), at(9, 60)
    c.rounded_rect(x0, y0, x1, y1, 0.02, fill=tint(ONE, 0.86), color=None, width=0, layer=BACK)
    d = lambda u: 100 * distance(model(u / 100), STONE)                                   # noqa: E731
    assert d(5) < 23 and d(9) < 23 and abs(best(STONE, START)[1] - 0.069) < 0.001
    lo = next(k / 100 for k in range(100, 700) if d(k / 100) < 60)
    curve(c, at, d, lo, 15, colour=ONE, width=2.2)
    for u in (3, 7, 10):
        mark(c, *at(u, d(u)), ONE)
        words(c, at(u, 0)[0] + (0.5 if u == 3 else 0), at(0, d(u))[1] + (0.15 if u == 3 else -0.4), rf"{d(u):.0f}\,\%", colour=ONE)
    words(c, at(7, 0)[0], at(0, 51)[1], "nearly as good")
    says(c, W - 0.2, 0.5, "computed")


@figure("e4-05-valley-of-pairs", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The start of the rock, from 1.5 to 5 times the chondrite, against the melted share that fits best. Squares lie on a line that rises from 4 percent at 2 to 17 percent at 5. The middle part, from about 2.4 to 4.1, is dark.")
def valley(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.4, 1.25, 11.8, 5.9), (1.5, 5.2), (0, 20), (2, 3, 4, 5), (0, 5, 10, 15, 20), "start of the rock, over the chondrite", "best melted share in percent", grid=True)
    pts = [(s / 20, *best(STONE, s / 20)) for s in range(36, 101)]
    good = [(s, F) for s, d, F in pts if d < 0.16]
    assert 2.3 < good[0][0] < 2.5 and 4.0 < good[-1][0] < 4.2
    c.path([at(s, 100 * F) for s, d, F in pts], color=GREY, width=1.6)
    c.path([at(s, 100 * F) for s, F in good], color=ONE, width=5)
    for s in (2.0, 2.5, 2.7, 3.0, 3.5, 4.0, 4.5, 5.0):
        mark(c, *at(s, 100 * best(STONE, s)[1]), ONE if 2.4 <= s <= 4.05 else GREY)
    x, y = at(2.7, 6.9)
    words(c, x + 0.15, y - 0.4, "our rock", pos="right")
    words(c, at(4.2, 0)[0], at(0, 7.3)[1], ["dark: a miss of", r"less than 16\,\%"], colour=ONE)
    says(c, W - 0.2, 0.5, "computed")


@figure("e4-05-the-basalt-that-does-not-fit", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Dots show basalt 556-2-1, which rises from 10 for cerium to 18 for lutetium. Three lines of models, for 5, 15 and 30 percent of melt, all fall from left to right.")
def fails(c):
    page(c, FULL, 2.8)
    at = pattern(c, (1.2, 1.2, 9.8, 6.1), (5, 60), (5, 10, 20, 50), elements=SIX)
    for F, colour in ((0.05, GREY), (0.15, GREY), (0.30, GREY)):
        m = model(F)
        assert m["Ce"] > m["Yb"]
        trail(c, at, m, colour, sign=mark, width=1.6)
        words(c, 10.0, at("Lu", m["Lu"])[1], rf"{100 * F:.0f}\,\% melted", pos="right", colour="mutedtext")
    trail(c, at, OTHER, TWO, width=2.2)
    for e in SIX:
        dot(c, *at(e, OTHER[e]), TWO, r=0.12)
    words(c, 10.0, at("Lu", OTHER["Lu"])[1] + 0.12, "the basalt", pos="right", colour=TWO)
    says(c, W - 0.2, 0.3, "measured dots, computed models")


@figure("e4-05-melted-twice", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Dots show basalt 556-2-1. Three lines are models. From a flat rock the line falls from left to right. After an earlier batch it is nearly level at 11 to 14. After earlier drops it rises from 9 to 16 and is nearest to the dots at the left.")
def twice(c):
    page(c, FULL, 2.8)
    at = pattern(c, (1.2, 1.2, 9.2, 6.1), (6, 30), (6, 8, 10, 15, 20, 30), elements=SIX)
    d, F = best(OTHER, START)
    flat = model(F)
    again = {e: kept(0.05, e) * rich(0.05, bulk(e)) for e in SIX}
    drops = {e: START * (1 - 0.041) ** (1 / bulk(e) - 1) * rich(0.024, bulk(e)) for e in SIX}
    assert abs(d - 0.37) < 0.005 and abs(distance(again, OTHER) - 0.24) < 0.005 and abs(distance(drops, OTHER) - 0.17) < 0.005
    for m, colour in ((flat, GREY), (again, THREE), (drops, ONE)):
        trail(c, at, m, colour, sign=mark, width=1.8)
    for e in SIX:
        dot(c, *at(e, OTHER[e]), TWO, r=0.12)
    words(c, at("Nd", 1)[0] + 0.2, at("Nd", 21)[1], "a flat rock", pos="right", colour="mutedtext")
    words(c, 9.4, at("Lu", OTHER["Lu"])[1], "dots: the basalt", pos="right", colour=TWO)
    words(c, 9.4, at("Lu", drops["Lu"])[1] + 0.1, "drops left before", pos="right", colour=ONE)
    words(c, 9.4, at("Lu", again["Lu"])[1] - 0.25, "a batch left before", pos="right", colour=THREE)
    says(c, W - 0.2, 0.3, "measured dots, computed models")
