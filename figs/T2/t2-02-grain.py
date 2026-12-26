"""T2, Chapter 2, the pictures of a grain that sinks: forces, times, a lake, a glass of milk, and the end of the law."""

from _t2 import says
from _t2_02 import (AIR, AMBER, BACK, BLUE, FULL, GREY, MOMENTUM, ROSE, STILL, dot, graph, math, page, random, rect, schiller, sink, ten, tint, words)

from chb.figlib import figure

FAT = "#CA8A04"


@figure("t2-02-forces-on-a-grain", size=(FULL, 2.9), kind="mechanism",
        alt="The same grain three times. At the start the weight points down and the lift, a shorter arrow, points up. A little later there is a "
            "drag as well. At the end lift and drag together are as long as the weight, and the speed stays the same.")
def forces(c):
    page(c, FULL, 2.9)
    lift, weight = 0.8, 2.1
    for k, (name, drag, v) in enumerate((("at the start", 0, 0), ("a little later", 0.6, 0.55), ("from then on", weight - lift, 1.2))):
        x, y = 2.2 + 4.4 * k, 4.0
        c.circle((x, y), 0.38, color="ink", width=1.1, fill=tint(GREY, 0.5))
        c.arrow((x, y - 0.4), (x, y - 0.4 - weight), color="ink", width=2.0)
        c.arrow((x, y + 0.4), (x, y + 0.4 + lift), color=BLUE, width=2.0)
        if drag:
            c.arrow((x, y + 0.4 + lift), (x, y + 0.4 + lift + drag), color=MOMENTUM, width=2.0)
            words(c, x + 0.15, y + 0.4 + lift + drag / 2, "drag", pos="right", colour=MOMENTUM)
            c.arrow((x + 1.0, 4.3), (x + 1.0, 4.3 - v), color=ROSE, width=1.3)
            words(c, x + 1.15, 4.3 - v / 2, "speed", pos="right", colour=ROSE)
        words(c, x + 0.15, y + 0.4 + lift / 2, "lift", pos="right", colour=BLUE)
        words(c, x + 0.15, y - 1.6, "weight", pos="right")
        words(c, x, 0.8, name)


@figure("t2-02-sinking-times", size=(FULL, 3.2), kind="graph",
        alt="The time for 10 centimetres against the size, with both axes in powers of ten. Three parallel falling lines: fat in milk at the top, "
            "sand in water in the middle, drops in air at the bottom. A grain of sand of 10 micrometres needs 18 minutes.")
def times(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.6, 1.4, 10.2, 7.0), (-0.5, 2.2), (-0.5, 6.5), [0, 1, 2], [0, 1, 2, 3, 4, 5, 6], "size in µm", "time for 10 cm in s",
              xticklabels=["1", "10", "100"], yticklabels=[ten(p) for p in range(7)])
    for a, b, rho_p, rho, eta, col, name in ((0.0, 1.0, 920, 1030, 1.5e-3, FAT, "fat in milk"), (-0.4, 2.0, 2650, 998, 1.0e-3, STILL, "sand in water"),
                                             (-0.4, 1.7, 998, AIR["rho"], AIR["eta"], BLUE, "drops in air")):
        t = lambda p: math.log10(0.1 / abs(sink(1e-6 * 10**p, rho_p, rho, eta)))      # noqa: E731,B023
        c.path([g(a, t(a)), g(b, t(b))], color=col, width=2.0)
        words(c, g(b, 0)[0] + 0.2, g(0, t(b))[1] + 0.12, name, pos="right", colour=col)
    y = math.log10(0.1 / sink(1e-5, 2650, 998, 1e-3))
    assert round(10**y / 60, 1) == 18.5
    dot(c, *g(1, y), 0.1, STILL)
    for s, name in ((60, "1 minute"), (3600, "1 hour"), (86400, "1 day")):
        v = g(0, math.log10(s))[1]
        c.segment((1.6, v), (10.6, v), color=GREY, width=0.6, dash="dashed")
        words(c, 10.75, v, name, pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "computed")


@figure("t2-02-sorting-by-water", size=(FULL, 2.7), kind="drawing",
        alt="A river comes from the left and runs into a lake, cut from the side. Gravel lies where the river ends, sand further out, and silt "
            "on the bottom far away. The arrows of the water get shorter on the way.")
def sorting(c):
    page(c, FULL, 2.7)
    bed = lambda x: 4.7 if x < 3.0 else 1.5 + 3.2 * math.exp(-(((x - 3.0) / 2.4) ** 1.3))     # noqa: E731
    xs = [0.3 + 12.8 * k / 90 for k in range(91)]
    c.path([(0.3, 5.7), *[(x, bed(x)) for x in xs], (13.1, 5.7)], closed=True, color=None, fill=tint(BLUE, 0.84), layer=BACK)
    c.path([(0.3, 0.9), *[(x, bed(x)) for x in xs], (13.1, 0.9)], closed=True, color=STILL, width=0.8, fill=tint(STILL, 0.78), layer=BACK)
    c.segment((0.3, 5.7), (13.1, 5.7), color=BLUE, width=1.2)
    rng = random.Random(11)
    for x0, x1, n, r, col in ((3.15, 5.0, 26, 0.13, GREY), (5.1, 8.2, 80, 0.055, AMBER), (8.4, 13.0, 190, 0.022, "ink")):
        for _ in range(n):
            x = rng.uniform(x0, x1)
            c.circle((x, bed(x) + r + rng.uniform(0, 2.2 * r)), r, color=col, width=0.4, fill=tint(col, 0.35))
    for x, v in ((0.6, 1.8), (3.2, 1.4), (6.0, 0.8), (9.2, 0.45)):
        c.arrow((x, 5.25), (x + v, 5.25), color="ink", width=1.4)
    words(c, 1.6, 6.15, "river")
    words(c, 9.0, 6.15, "lake")
    words(c, 5.6, 3.95, "gravel", colour="mutedtext")
    words(c, 7.2, 2.75, "sand", colour=AMBER)
    words(c, 10.8, 2.35, "silt")
    for k, (x, r, col) in enumerate(((7.4, 0.13, GREY), (9.0, 0.055, AMBER), (10.8, 0.022, "ink"))):
        c.circle((x, 4.4 - 0.3 * (2 - k)), r, color=col, width=0.4, fill=tint(col, 0.35))
        c.arrow((x, 4.2 - 0.3 * (2 - k)), (x + 0.15 + 0.35 * k, (3.2, 3.5, 4.1)[k] - 0.1 * (2 - k)), color=GREY, width=0.8, dash="dashed")


@figure("t2-02-cream-on-milk", size=(FULL, 2.9), kind="particles",
        alt="Two glasses of milk after a day. In the left one, with balls of 3 micrometres, the lowest 3 centimetres are free of fat and the balls "
            "crowd at the top. In the right one, with balls of 0.4 micrometres, the fat is everywhere.")
def cream(c):
    page(c, FULL, 2.9)
    cm, high = 0.48, 10.0                                              # cm on the page for 1 cm of milk
    for x, d, r, n, name in ((2.2, 3.0, 0.11, 70, "balls of 3 µm"), (8.2, 0.4, 0.035, 260, "balls of 0.4 µm")):
        up = -8.64e6 * sink(1e-6 * d, 920, 1030, 1.5e-3)
        rect(c, x, 1.3, x + 2.8, 1.3 + cm * high, colour=None, fill="#E8E2CF", k=0.35, width=0, layer=BACK)
        c.path([(x, 1.3 + cm * high + 0.35), (x, 1.3), (x + 2.8, 1.3), (x + 2.8, 1.3 + cm * high + 0.35)], color=GREY, width=1.5)
        rng = random.Random(5)
        for _ in range(n):
            h = min(rng.uniform(0, high) + up, high - rng.uniform(0, 0.8) - r / cm)
            c.circle((x + rng.uniform(0.14, 2.66), 1.3 + cm * max(h, r / cm + 0.05)), r, color=FAT, width=0.5, fill=tint(FAT, 0.35))
        words(c, x + 1.4, 0.8, name)
        if up > 1:
            c.arrow((x + 3.05, 1.3), (x + 3.05, 1.3 + cm * up), color=ROSE, width=1.0, both=True)
            words(c, x + 3.2, 1.3 + cm * up / 2, "3.1 cm", pos="right", colour=ROSE)
            words(c, x + 3.05, 1.3 + cm * 9.4, "cream", pos="right", colour=FAT)
        else:
            words(c, x + 3.05, 1.3 + cm * 0.6, f"{10 * up:.1f} mm", pos="right", colour=ROSE)
    words(c, 6.7, 6.95, "after a day")
    says(c, 13.2, 0.3, "computed")


@figure("t2-02-where-stokes-stops", size=(FULL, 2.9), kind="graph",
        alt="The drag divided by the drag of Stokes against the Reynolds number from 0.01 to 100 in powers of ten. The line stays at 1 up to about "
            "0.1, is 1.15 at 1 and climbs to 4.5 at 100.")
def stops(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.6, 1.4, 10.4, 6.1), (-2, 2), (0, 5), [-2, -1, 0, 1, 2], [0, 1, 2, 3, 4, 5], "Reynolds number", "drag, divided by the drag of Stokes",
              xticklabels=["0.01", "0.1", "1", "10", "100"])
    c.segment(g(-2, 1), g(2, 1), color=GREY, width=1.2, dash="dashed")
    c.path([g(p / 20, schiller(10 ** (p / 20))) for p in range(-40, 41)], color=MOMENTUM, width=2.0)
    words(c, 10.6, g(0, 1)[1], "Stokes", pos="right", colour="mutedtext")
    words(c, 10.6, g(0, 4.5)[1], "the fit", pos="right", colour=MOMENTUM)
    for p, t, dy in ((0, "1.15", 0.4), (1, "1.7", 0.4), (2, "4.5", 0)):
        dot(c, *g(p, schiller(10**p)), 0.1, MOMENTUM)
        if p < 2:
            words(c, g(p, 0)[0] - 0.1, g(0, schiller(10**p))[1] + dy, t, pos="left", colour=MOMENTUM)
    words(c, g(-1.95, 0)[0], g(0, 1.6)[1], "here the law holds", pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "computed")
