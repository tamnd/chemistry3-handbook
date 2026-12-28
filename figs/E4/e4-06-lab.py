"""E4, Chapter 6: the map of the paper lab. The twelve places are invented: the temperature rises to the east and the pressure to the south."""

from _e4_gba import (
    AND,
    AS,
    FULL,
    GREY,
    INK,
    KA,
    KS,
    KY,
    PALE,
    SIL,
    Plot,
    bold,
    figure,
    lines,
    page,
    pressure,
    tint,
    way,
    words,
)

PLACES = ((4, 27, "A"), (16, 26, "A"), (27, 26, "A"), (37, 28, "A"), (5, 15, "K"), (10, 17, "K A"), (25, 19, "A S"), (35, 14, "S"), (3, 5, "K"), (18, 5, "K"), (25, 8, "K S"), (36, 6, "S"))


def north(x, reaction):
    """How far north the line of a reaction runs at x km east, for 462 °C + 4.6 °C/km and 0.68 GPa - 0.0165 y - 0.0015 x."""
    return (0.68 - 0.0015 * x - pressure(reaction, 462 + 4.6 * x)) / 0.0165


def places(c):
    page(c, FULL, 3.3)
    p = Plot(c, (1.5, 1.25, 10.1, 7.65), (0, 40), (0, 30))
    for x, y, _ in PLACES:
        t, q = 462 + 4.6 * x, 0.68 - 0.0165 * y - 0.0015 * x
        assert 470 < t < 640 and q > 0.15
    return p


def finish(c, p):
    for k in range(1, 9):
        p.line((5 * k, 0), (5 * k, 30), color=PALE, width=0.6)
    for k in range(1, 7):
        p.line((0, 5 * k), (40, 5 * k), color=PALE, width=0.6)
    p.axes((0, 10, 20, 30, 40), (0, 10, 20, 30), "km to the east", "km to the north")
    for n, (x, y, found) in enumerate(PLACES, 1):
        p.ring(x, y)
        u, v = p.at(x, y)
        up = 1 if n in (6, 11) else -1                        # the letters stand clear of the line through the place
        words(c, u - 0.2, v - 0.3 * up, str(n), color=GREY)
        bold(c, u + 0.2, v + 0.28 * up, found, pos="right")


@figure("e4-06-lab-map-of-a-mountain", size=(FULL, 3.3), aspect="auto", kind="map",
        alt="A map 40 km wide and 30 km high with twelve numbered rings and letters. In the north A at 1, 2, 3 and 4. In the west and south K at 5, 9 and 10. In the east S at 8 and 12. K and A at 6, A and S at 7, K and S at 11.")
def lab_map(c):
    """E4, Chapter 6, fig:gba-lab-map."""
    p = places(c)
    finish(c, p)
    lines(c, 10.5, 6.9, ["K kyanite", "A andalusite", "S sillimanite"], step=0.55)
    way(c, (11.2, 3.2), (11.2, 4.4))
    words(c, 11.5, 4.1, "north", pos="right")
    lines(c, 10.5, 2.3, ["Twelve places,", "all invented"], color=GREY)


@figure("e4-06-lab-map-answer", size=(FULL, 3.3), aspect="auto", kind="map",
        alt="The same map with three coloured fields. Kyanite fills the southwest, andalusite the north and sillimanite the southeast. The three lines meet about 15 km east and 15 km north.")
def lab_answer(c):
    """E4, Chapter 6, fig:gba-lab-answer."""
    p = places(c)
    xm, ym = 15.1, north(15.1, KA)
    ka = [(x, north(x, KA)) for x in (0, 5, 10)] + [(xm, ym)]
    ks = [(xm, ym)] + [(x, north(x, KS)) for x in (20, 25, 30, 35, 37.2)]
    sa = [(xm, ym)] + [(x, north(x, AS)) for x in (20, 25, 30, 35, 40)]
    p.field([(0, 0), *ka, *ks[1:-1], (37.2, 0)], tint(KY, 0.8))
    p.field([(0, 30), *ka, *sa[1:], (40, 30)], tint(AND, 0.75))
    p.field([*sa, (40, 0), (37.2, 0), *ks[1:-1][::-1]], tint(SIL, 0.72))
    finish(c, p)
    for pts in (ka, ks[:-1] + [(37.2, 0)], sa):
        p.points([x for x, _ in pts], [y for _, y in pts], color=INK, width=1.8)
    lines(c, 10.5, 6.9, ["K kyanite"], color=KY)
    lines(c, 10.5, 6.35, ["A andalusite"], color=AND)
    lines(c, 10.5, 5.8, ["S sillimanite"], color=SIL)
    lines(c, 10.5, 4.2, ["The lines meet", "at 532 °C and", "0.41 GPa."])
