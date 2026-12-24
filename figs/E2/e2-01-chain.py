"""E2, Chapter 1, Section 5: the way of a mercury atom, and two tubs on a stair."""

from _e2_01 import (
    AIR,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Plot,
    figure,
    fish,
    np,
    page,
    sign,
    tap,
    tint,
    tub,
    way,
    words,
)


def tree(c, x, y, s=0.5):
    c.polygon([(x - 0.1 * s, y), (x + 0.1 * s, y), (x + 0.1 * s, y + 0.5 * s), (x - 0.1 * s, y + 0.5 * s)], fill="#A16207", color=INK, width=0.6)
    for k in range(3):
        c.polygon([(x - (0.7 - 0.16 * k) * s, y + (0.45 + 0.55 * k) * s), (x + (0.7 - 0.16 * k) * s, y + (0.45 + 0.55 * k) * s), (x, y + (1.35 + 0.55 * k) * s)], fill=tint(LIFE, 0.45), color=LIFE, width=0.8)


def step(c, x, y, n):
    c.circle((x, y), 0.2, color=STUFF, fill="white", width=1.1)
    words(c, x, y - 0.005, str(n), STUFF, size=FINE)


@figure("e2-01-mercury-chimney-to-tuna", size=(FULL, 3.6), kind="story",
        alt="A cut through land and sea. On the left a chimney gives mercury to the air, step 1. It stays in the air about six months, step 2, falls on a forest, step 3, where the leaves and the upper soil hold it for years and the lower soil for centuries. Arrows lead from the soil and from the sea back to the air. "
            "A river takes a part to the sea, step 4. In the sea bacteria change it, step 5, and small living things and then a tuna take it up, step 6. At the ground of the deep sea lies the mud, step 7, where the round ends.")
def mercury(c):
    page(c, FULL, 3.6)
    W = 13.46
    # land and sea
    land = [(0.2, 4.9), (6.0, 4.9), (6.7, 4.45), (7.3, 3.9), (8.0, 2.0), (8.6, 1.25), (W - 0.2, 1.05), (W - 0.2, 0.4), (0.2, 0.4)]
    sea = [(6.75, 4.4), (W - 0.2, 4.4), (W - 0.2, 1.05), (8.6, 1.25), (8.0, 2.0), (7.3, 3.9)]
    c.polygon(land, fill=tint(SOIL, 0.82), color=None, layer=FILL)
    c.polygon([(0.2, 4.9), (6.0, 4.9), (6.35, 4.67), (5.8, 4.1), (0.2, 4.1)], fill=tint(SOIL, 0.62), color=None, layer=FILL)
    c.polygon(sea, fill=tint(BLUE, 0.5), color=None, layer=FILL)
    c.polygon([(7.3, 3.9), (8.0, 2.0), (8.6, 1.25), (W - 0.2, 1.05), (W - 0.2, 3.3), (7.52, 3.3)], fill=tint(WATER, 0.62), color=None, layer=FILL)
    c.path(land[:7], color=SOIL, width=1.2)
    c.segment((6.75, 4.4), (W - 0.2, 4.4), color=WATER, width=1.2)
    c.polygon([(8.6, 1.25), (W - 0.2, 1.05), (W - 0.2, 0.75), (8.35, 0.95), (8.2, 1.75)], fill="#78716C", color=None)
    # the works with a chimney
    c.polygon([(0.5, 4.9), (1.5, 4.9), (1.5, 5.45), (0.5, 5.45)], fill="#E5E7EB", color=INK, width=0.9)
    c.polygon([(0.72, 5.45), (1.02, 5.45), (0.97, 6.5), (0.77, 6.5)], fill="#9CA3AF", color=INK, width=0.9)
    for x, s in ((3.5, 0.55), (4.05, 0.7), (4.6, 0.5), (5.05, 0.62)):
        tree(c, x, 4.9, s)
    # the ways
    ways = {"width": 1.5, "head": 0.22}
    way(c, (1.1, 6.75), (3.3, 7.95), **ways)
    way(c, (6.4, 7.75), (4.6, 6.35), **ways)
    way(c, (2.6, 5.0), (3.0, 7.3), colour=GREY, **ways)
    way(c, (8.15, 7.75), (8.15, 4.5), **ways)
    way(c, (9.1, 4.5), (9.1, 7.75), colour=GREY, **ways)
    way(c, (5.7, 4.45), (6.95, 3.95), **ways)
    way(c, (9.6, 3.9), (10.55, 3.9), **ways)
    way(c, (8.3, 2.95), (8.85, 1.35), **ways)
    # living things in the sea
    for a, b in ((8.75, 3.85), (9.0, 4.05), (9.2, 3.75), (9.02, 3.6)):
        c.circle((a, b), 0.055, color=LIFE, fill=LIFE, width=0.5)
    fish(c, 11.6, 3.85, 0.62)
    # names and times
    sign(c, "air", 5.35, 8.35, 0.34)
    words(c, 5.85, 8.35, r"air: about 6 months", AIR, pos="right")
    words(c, 0.4, 4.5, r"leaves, upper soil: less than ten years", SOIL, pos="right", size=FINE)
    words(c, 0.4, 3.3, r"lower soil:", SOIL, pos="right", size=FINE)
    words(c, 0.4, 2.9, r"centuries to thousands of years", SOIL, pos="right", size=FINE)
    words(c, 13.1, 4.75, r"upper sea: less than a year", WATER, pos="left", size=FINE)
    words(c, 13.1, 2.6, r"deep sea:", WATER, pos="left", size=FINE)
    words(c, 13.1, 2.2, r"centuries to thousands of years", WATER, pos="left", size=FINE)
    words(c, 13.1, 1.45, r"mud: the end of the round", INK, pos="left", size=FINE)
    words(c, 11.75, 3.15, "tuna", LIFE, size=FINE)
    words(c, 1.95, 5.75, "back", GREY, size=FINE)
    words(c, 9.6, 6.2, "back", GREY, size=FINE)
    for x, y, n in ((1.95, 7.65, 1), (4.75, 8.35, 2), (5.75, 6.8, 3), (6.55, 4.75, 4), (8.35, 3.95, 5), (12.85, 3.9, 6), (8.2, 1.35, 7)):
        step(c, x, y, n)


@figure("e2-01-two-tubs", size=(FULL, 2.8), kind="graph",
        alt="Left: two tubs on a stair, three days after the tap was shut. The upper one has a wide hole and is nearly empty, with 5 percent. The lower one has a narrow hole and still holds 82 percent. Right: both stores against time from 0 to 30 days. The upper curve falls at once, the lower one takes thirty days to come to 5 percent.")
def two(c):
    page(c, FULL, 2.8)
    day = 3.0
    first = lambda t: np.exp(-np.asarray(t, float))
    second = lambda t: (np.exp(-np.asarray(t, float) / 10) - 0.1 * np.exp(-np.asarray(t, float))) / 0.9
    c.polygon([(0.2, 0.75), (0.2, 3.65), (2.5, 3.65), (2.5, 0.75)], fill="#E7E5E4", color=GREY, width=0.8)
    c.segment((0.2, 0.75), (5.2, 0.75), color=GREY, width=0.8)
    tap(c, 1.4, 6.0, shut=True)
    full = 0.85
    tub(c, 0.4, 4.1, 2.5, 5.5, full * float(first(day)), hole=0.5)
    c.path([(1.45, 4.05), (1.45, 3.85), (3.4, 3.85), (3.4, 3.45)], color=WATER, width=1.6)
    tub(c, 2.8, 1.55, 4.9, 2.95, full * float(second(day)), hole=0.14)
    c.segment((3.85, 1.5), (3.85, 0.95), color=WATER, width=1.4)
    for x0, x1, y in ((0.4, 2.5, 4.1), (2.8, 4.9, 1.55)):
        c.segment((x0, y + full * 1.4), (x1, y + full * 1.4), color=GREY, width=0.9, dash="dashed")
    words(c, 2.65, 4.95, "5 percent", pos="right")
    words(c, 2.65, 5.4, "stays 1 day", GREY, pos="right")
    words(c, 1.35, 2.35, "82 percent", pos="center")
    words(c, 1.35, 1.9, "stays 10 days", GREY, pos="center")
    words(c, 2.7, 0.35, "three days after the tap was shut")
    p = Plot(c, (6.9, 1.15, 13.0, 6.1), (0, 30), (0, 105))
    p.axes((0, 10, 20, 30), (0, 25, 50, 75, 100), "days after the stop", "percent of the old store")
    p.upright(day, 0, 105, color=GREY)
    p.curve(lambda t: 100 * first(t), color=STUFF, width=1.8)
    p.curve(lambda t: 100 * second(t), color=COMPUTED, width=1.8, dash="densely dashed")
    p.dots([day, day], [100 * float(first(day)), 100 * float(second(day))], r=2.6)
    p.text(4.3, 11, "upper tub", STUFF, pos="right")
    p.text(9.3, 53, "lower tub", COMPUTED, pos="right")
