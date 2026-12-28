"""T2, Chapter 2, the pictures of the pipe: the plug, the profile, the four halvings, the narrow place, and two old stories."""

from _t2 import says
from _t2_02 import (BACK, BLUE, BLUE_SOFT, FULL, GREY, MOMENTUM, ROSE, STILL, dot, flux, graph, hatch, math, page, random, rect, tint, words)

from chb.figlib import figure

BRASS, DYE = "#8A6D3B", "#9D174D"


def ring(c, x, y, r, colour=BLUE, k=0.75, width=1.1):
    """A pipe cut across."""
    c.circle((x, y), r, color=colour, width=width, fill=tint(colour, k))


@figure("t2-02-pipe-ring", size=(FULL, 2.7), kind="mechanism",
        alt="A pipe cut along its axis, with a plug of liquid of the radius r inside. The pressure pushes on the left end, a smaller pressure "
            "on the right end, and arrows along the side of the plug point backwards. Beside it the pipe cut across.")
def plug(c):
    page(c, FULL, 2.7)
    rect(c, 1.0, 1.9, 9.2, 5.1, colour=None, fill=BLUE, k=0.92, width=0, layer=BACK)
    hatch(c, 1.0, 5.1, 9.2, 5.4)
    hatch(c, 1.0, 1.6, 9.2, 1.9)
    rect(c, 2.4, 2.6, 7.6, 4.4, colour=BLUE, fill=BLUE, k=0.68, width=1.2)
    for dy in (-0.55, 0, 0.55):
        c.arrow((1.3, 3.5 + dy), (2.36, 3.5 + dy), color="ink", width=1.6)
        c.arrow((8.25, 3.5 + dy), (7.64, 3.5 + dy), color="ink", width=1.6)
    for y in (4.62, 2.38):
        for x in (3.3, 5.0, 6.7):
            c.arrow((x + 0.45, y), (x - 0.45, y), color=MOMENTUM, width=1.6)
    c.segment((1.0, 3.5), (9.2, 3.5), color=GREY, width=0.6, dash="dashed")
    c.arrow((5.0, 3.5), (5.0, 4.4), color="ink", width=0.8)
    words(c, 5.2, 3.95, "$r$", pos="right")
    words(c, 1.3, 5.85, "pressure pushes on both ends", pos="right")
    words(c, 9.2, 5.85, "drag", pos="left", colour=MOMENTUM)
    c.arrow((2.4, 1.2), (7.6, 1.2), color="ink", width=0.7, both=True)
    words(c, 5.0, 0.8, "length $L$")
    c.circle((11.4, 3.5), 1.9, color=STILL, width=1.0, fill=tint(STILL, 0.86), layer=BACK)
    c.circle((11.4, 3.5), 1.6, color=STILL, width=1.0, fill=tint(BLUE, 0.92), layer=BACK)
    c.circle((11.4, 3.5), 0.9, color=BLUE, width=1.2, fill=tint(BLUE, 0.68))
    c.arrow((11.4, 3.5), (12.3, 3.5), color="ink", width=0.8)
    c.arrow((11.4, 3.5), (11.4 - 1.13, 3.5 - 1.13), color="ink", width=0.8)
    words(c, 11.85, 3.75, "$r$")
    words(c, 10.42, 2.85, "$R$")
    words(c, 11.4, 0.8, "cut across")


@figure("t2-02-pipe-profile", size=(FULL, 2.9), kind="graph",
        alt="The speed across a pipe from one wall to the other. It is a parabola with 0.64 metres in a second on the axis and zero at both "
            "walls. A dashed line at 0.32 is the mean.")
def parabola(c):
    page(c, FULL, 2.9)
    g = graph(c, (2.6, 1.4, 10.6, 6.0), (-1, 1), (0, 0.7), [-1, -0.5, 0, 0.5, 1], [0, 0.2, 0.4, 0.6], "distance from the axis in mm", "speed in m/s")
    rect(c, 2.6, 1.4, 10.6, 6.0, colour=None, fill=BLUE, k=0.95, width=0, layer=BACK)
    hatch(c, 10.6, 1.4, 11.0, 6.0)
    c.segment((2.6, 1.4), (2.6, 6.0), color=STILL, width=2.4)
    top = 2 * 1e-6 / (math.pi * 1e-6)
    assert round(top, 2) == 0.64
    c.path([g(k / 40, top * (1 - (k / 40) ** 2)) for k in range(-40, 41)], color=MOMENTUM, width=2.0)
    c.segment(g(-1, top / 2), g(1, top / 2), color=ROSE, width=1.0, dash="dashed")
    words(c, 11.2, g(0, top / 2)[1], "mean: 0.32", pos="right", colour=ROSE)
    words(c, g(0.38, 0)[0], g(0, 0.62)[1], "0.64 on the axis", pos="right", colour=MOMENTUM)
    x = g(-0.62, 0)[0]
    flux(c, (x + 0.5, 2.0), (x - 0.9, 2.0), "momentum", width=1.8)
    flux(c, (13.2 - x - 0.5, 2.0), (13.2 - x + 0.9, 2.0), "momentum", width=1.8)
    says(c, 13.2, 0.3, "computed")


@figure("t2-02-check-predict-pipe", size=(FULL, 2.9), kind="story",
        alt="Five bars for the flow. The first is whole. Each next bar is half of the one before: a half, a quarter, an eighth, a sixteenth. "
            "The first two halvings are named area, the last two are named speed. On the right a wide and a narrow pipe.")
def halvings(c):
    page(c, FULL, 2.9)
    for k in range(5):
        x, h = 0.7 + 1.85 * k, 4.4 / 2**k
        rect(c, x, 1.4, x + 1.0, 1.4 + h, colour=BLUE, fill=BLUE, k=0.35 if k in (0, 4) else 0.75)
        words(c, x + 0.5, 0.95, ("1", "1/2", "1/4", "1/8", "1/16")[k])
        if k < 4:
            col = STILL if k < 2 else MOMENTUM
            y = 1.4 + 4.4 / 2**k + 0.25
            c.path([(x + 0.6, y), (x + 1.4, y + 0.3), (x + 2.15, max(1.4 + h / 2 + 0.2, 1.75))], color=col, width=1.3, arrow="->", smooth=True)
            words(c, x + 1.7, y + 0.5, "area" if k < 2 else "speed", colour=col, pos="right" if k < 3 else "center")
    words(c, 4.9, 0.45, "flow, with the same pressure")
    ring(c, 11.7, 4.8, 1.2)
    ring(c, 11.7, 2.4, 0.6)
    words(c, 11.7, 6.35, "flow 1")
    words(c, 11.7, 1.4, "flow 1/16")


@figure("t2-02-vsc-fourth-power", size=(FULL, 2.9), kind="graph",
        alt="The flow through a pipe against its radius, both as a share of the full pipe. The curve stays low for a long time and then climbs "
            "steeply. At a radius of 0.5 the flow is 0.06, and at 0.9 it is 0.66.")
def fourth(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.4, 1.4, 9.4, 6.2), (0, 1), (0, 1), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 0.25, 0.5, 0.75, 1], "radius, as a share of the full pipe",
              "flow, as a share")
    c.path([g(k / 60, (k / 60) ** 4) for k in range(61)], color=BLUE, width=2.0)
    for r, t, dx, dy, pos in ((0.5, "half the radius: 1/16", -0.15, 0.4, "left"), (0.9, "a tenth less: 0.66", -0.25, 0.1, "left"), (1, "", 0, 0, "left")):
        dot(c, *g(r, r**4), 0.1, BLUE)
        if t:
            words(c, g(r, 0)[0] + dx, g(0, r**4)[1] + dy, t, pos=pos)
    for y, r in ((5.2, 1.0), (3.4, 0.9), (1.9, 0.5)):
        ring(c, 10.7, y, 0.7 * r)
        rect(c, 12.0, y - 0.6, 12.8, y - 0.6 + 1.2 * r**4, colour=None, fill=BLUE, k=0.4, width=0)
        c.path([(12.0, y + 0.7), (12.0, y - 0.6), (12.8, y - 0.6), (12.8, y + 0.7)], color="ink", width=1.1)
    words(c, 10.7, 0.75, "pipe")
    words(c, 12.4, 0.75, "flow")


@figure("t2-02-narrow-place", size=(FULL, 3.2), kind="graph",
        alt="A pipe with a narrow place in the middle, one tenth of its length and half as wide. Below it the pressure along the pipe: it falls "
            "slowly by 18 %, then steeply by 64 % in the narrow place, then slowly by the last 18 %.")
def narrow(c):
    page(c, FULL, 3.2)
    x0, w = 1.6, 10.4
    a, b = x0 + 0.45 * w, x0 + 0.55 * w
    low = [(x0, 5.9), (a, 5.9), (a, 6.3), (b, 6.3), (b, 5.9), (x0 + w, 5.9)]
    high = [(x, 13.4 - y) for x, y in low]
    c.path([*low, *reversed(high)], closed=True, color=None, fill=tint(BLUE, 0.85), layer=BACK)
    for wall in (low, high):
        c.path(wall, color=STILL, width=2.2)
    c.arrow((x0 + 0.4, 6.7), (x0 + 2.0, 6.7), color="ink", width=1.6)
    c.arrow((x0 + w - 2.0, 6.7), (x0 + w - 0.4, 6.7), color="ink", width=1.6)
    g = graph(c, (x0, 1.4, x0 + w, 4.7), (0, 100), (0, 100), [0, 20, 40, 60, 80, 100], [0, 25, 50, 75, 100], "way along the pipe in \\%", "pressure in \\%", over=0.12)
    p1, p2 = 100 - 100 * 4.5 / 25, 100 * 4.5 / 25
    assert round(p1 - p2) == 64
    c.path([g(0, 100), g(45, p1), g(55, p2), g(100, 0)], color=ROSE, width=2.0)
    for x in (a, b):
        c.segment((x, 5.9), (x, 1.4), color=GREY, width=0.6, dash="dashed")
    words(c, b + 0.25, g(0, 55)[1], "64 \\% of the pressure is lost here", pos="right", colour=ROSE)
    says(c, 13.2, 0.3, "computed")


@figure("t2-02-sixteen-thin-for-one", size=(FULL, 2.7), kind="drawing",
        alt="On the left one wide pipe cut across. On the right sixteen pipes of half the width in four rows. Between them the words: the same "
            "flow. The sixteen have four times the area and eight times the wall.")
def sixteen(c):
    page(c, FULL, 2.7)
    ring(c, 2.4, 4.2, 1.3)
    words(c, 5.6, 4.4, "the same flow")
    c.arrow((4.8, 3.95), (6.4, 3.95), color="ink", width=0.9, both=True)
    for i in range(4):
        for j in range(4):
            ring(c, 8.3 + 1.36 * i, 1.56 + 1.36 * j, 0.65, width=1.0)
    words(c, 2.4, 2.2, ["one pipe:", "area 1, wall 1"])
    words(c, 5.7, 1.1, ["sixteen of half the width:", "area 4, wall 8"])


@figure("t2-02-history-poiseuille", size=(FULL, 2.9), kind="story",
        alt="Two columns. Gotthilf Hagen in Berlin sends water from a tank through a brass tube, 1839, and finds the power 4.12. Jean Poiseuille "
            "in Paris thinks of thin blood vessels and uses thin glass tubes, 1840 and 1846. Both lead to the same law.")
def history(c):
    page(c, FULL, 2.9)
    for x, name, place, when in ((3.4, "Gotthilf Hagen", "Berlin", "1839"), (10.0, "Jean Poiseuille", "Paris", "1840 and 1846")):
        words(c, x, 6.95, name, colour="ink")
        words(c, x, 6.5, f"{place}, {when}", colour="mutedtext")
    # a tank and a tube of brass
    rect(c, 1.0, 3.0, 2.6, 5.3, colour=None, fill=BLUE, k=0.75, width=0, layer=BACK)
    c.path([(1.0, 5.8), (1.0, 3.0), (2.6, 3.0), (2.6, 5.8)], color="ink", width=1.4)
    rect(c, 2.6, 3.35, 5.0, 3.6, colour=BRASS, fill=BRASS, k=0.3, width=1.0)
    c.path([(5.0, 3.48), (5.3, 3.4), (5.45, 2.7)], color=BLUE, width=2.0, smooth=True)
    c.arrow((0.75, 3.5), (0.75, 5.3), color="ink", width=0.8, both=True)
    words(c, 3.8, 4.05, "tube of brass", colour=BRASS)
    words(c, 3.4, 2.2, "his number for the power: 4.12")
    # a vessel that branches
    col = "#B91C1C"
    c.path([(7.7, 4.5), (9.2, 4.5)], color=tint(col, 0.35), width=9)
    for s in (1, -1):
        c.path([(9.1, 4.5), (9.9, 4.5 + 0.55 * s), (10.8, 4.5 + 0.6 * s)], color=tint(col, 0.35), width=5, smooth=True)
        for t in (1, -1):
            c.path([(10.7, 4.5 + 0.6 * s), (11.2, 4.5 + 0.6 * s + 0.25 * t), (12.4, 4.5 + 0.6 * s + 0.27 * t)], color=tint(col, 0.35), width=2.2, smooth=True)
    words(c, 10.0, 2.95, "the thinnest vessels of the body", colour=col)
    words(c, 10.0, 2.2, "thin tubes in his laboratory")
    c.arrow((4.0, 1.85), (5.6, 1.25), color="ink", width=1.0)
    c.arrow((9.4, 1.85), (7.8, 1.25), color="ink", width=1.0)
    words(c, 6.7, 0.8, "flow goes with the fourth power of the radius")


def wander(rng, x0, x1, y, start, grow, n=70):
    """A thread that is straight up to `start` and shakes more and more after it."""
    out, phase = [], rng.uniform(0, 6)
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        a = min(max(0, x - start) * grow, 0.36)
        out.append((x, y + a * math.sin(5.5 * x + phase) * math.cos(1.9 * x)))
    return out


@figure("t2-02-ring-of-dye", size=(FULL, 2.8), kind="drawing",
        alt="Two glass pipes with a thin tube that brings coloured water to their mouths. In the slow flow the thread stays straight through "
            "the whole pipe. In the fast flow it begins to shake in the middle and then fills the pipe with curls.")
def dye(c):
    page(c, FULL, 2.8)
    rng = random.Random(3)
    for y, v, name in ((5.0, 0.8, "slow"), (1.9, 2.0, "fast")):
        rect(c, 2.6, y - 0.5, 13.0, y + 0.5, colour=None, fill=BLUE, k=0.92, width=0, layer=BACK)
        for s in (1, -1):
            c.path([(1.9, y + 0.95 * s), (2.6, y + 0.5 * s), (13.0, y + 0.5 * s)], color=GREY, width=1.6)
        words(c, 0.35, y, name, pos="right")
        c.arrow((2.7, y - 0.95), (2.7 + v, y - 0.95), color="ink", width=1.6)
        c.segment((1.5, y), (2.4, y), color=GREY, width=3.0)
        c.path([(2.4, y), (2.6, y)], color=DYE, width=1.8)
        if name == "slow":
            c.segment((2.4, y), (13.0, y), color=DYE, width=1.8)
        else:
            c.path(wander(rng, 2.5, 8.6, y, 6.2, 0.16), color=DYE, width=1.8)
            rect(c, 8.6, y - 0.46, 13.0, y + 0.46, colour=None, fill=DYE, k=0.82, width=0, layer=BACK)
            for i in range(26):
                x, z, r, a = 8.8 + 0.16 * i, y + rng.uniform(-0.22, 0.22), rng.uniform(0.08, 0.2), rng.uniform(0, 6)
                c.path([(x + r * (1 - k / 40) * math.cos(a + k / 3.2), z + r * (1 - k / 40) * math.sin(a + k / 3.2)) for k in range(24)], color=DYE, width=0.9)
    words(c, 8.0, 3.95, "the thread stays a thread")
    words(c, 8.0, 0.85, "it breaks up and colours all the water")
