"""T2, Chapter 6, the pictures of the fourth section: the straw of ten metres, warm water, the pump in the cellar, the bubbles."""

from _t2_06 import (BACK, BLUE, FULL, G, GREY, HEAT, ROSE, cross, density, dot, graph, hook, math, page, person, pump, rect, says, tank, tint,
                    vapour, words)

from chb.figlib import figure

HIGH = lambda t: (101.325 - vapour(t)) * 1e3 / density(t) / G          # noqa: E731  the greatest height of suction in m


@figure("t2-06-straw-of-ten-metres", size=(FULL, 3.6), kind="apparatus",
        alt="An upright pipe stands with its lower end in open water. It is closed at the top. Water fills it up to 10.1 metres, and above it is only "
            "vapour. Arrows of the air press down on the open water. A person stands beside it for the scale.")
def straw(c):
    page(c, FULL, 3.6)
    y0, m = 1.5, 0.62                                                  # the open water, and 1 m on the page
    rect(c, 1.2, 0.5, 9.0, y0, colour=None, fill=BLUE, k=0.75, width=0, layer=BACK)
    c.path([(1.2, 2.0), (1.2, 0.5), (9.0, 0.5), (9.0, 2.0)], color="ink", width=1.4)
    top = y0 + m * HIGH(20)
    rect(c, 5.0, 0.95, 5.6, top, colour=None, fill=BLUE, k=0.62, width=0, layer=BACK)
    c.path([(5.0, 0.9), (5.0, y0 + 11.6 * m), (5.6, y0 + 11.6 * m), (5.6, 0.9)], color="ink", width=1.6)
    c.segment((1.2, y0), (5.0, y0), color=BLUE, width=1.2)
    c.segment((5.6, y0), (9.0, y0), color=BLUE, width=1.2)
    c.segment((5.0, top), (5.6, top), color=BLUE, width=1.2)
    for x in (1.9, 2.8, 3.7, 6.9, 7.7, 8.5):
        c.arrow((x, 3.1), (x, y0 + 0.08), color=ROSE, width=1.8)
    words(c, 2.8, 3.8, ["the air", "pushes"], colour=ROSE)
    c.arrow((5.3, 0.7), (5.3, 2.4), color=ROSE, width=1.6)
    c.arrow((4.5, y0), (4.5, top), color="ink", width=0.8, both=True)
    words(c, 4.35, 5.6, "10.1 m", pos="left")
    words(c, 6.0, top + 0.5, ["only a little vapour,", "nearly no pressure"], pos="right")
    words(c, 6.0, 5.6, ["water, held up", "from below"], pos="right", colour=BLUE)
    c.segment((9.6, y0), (13.0, y0), color=GREY, width=1.2)
    person(c, 11.0, y0, 1.7 * m)
    words(c, 11.5, y0 + 0.5, "1.7 m", pos="right")
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-suction-with-temperature", size=(FULL, 3.0), kind="graph",
        alt="The greatest height of suction against the temperature of the water. It is 10.3 metres at 0 degrees, 10.1 at 20, 8.4 at 60 and zero at 100. A "
            "second line lies 3.5 metres lower and reaches zero near 88 degrees.")
def warm(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.4, 9.6, 6.5), (0, 100), (0, 11), [0, 20, 40, 60, 80, 100], [0, 2, 4, 6, 8, 10], "temperature of the water in °C", "height above the open water in m")
    c.path([g(t, max(HIGH(t), 0)) for t in range(101)], color=BLUE, width=2.0)
    low = [(t / 4, HIGH(t / 4) - 3.5) for t in range(401) if HIGH(t / 4) >= 3.5]
    c.path([g(a, b) for a, b in low], color=ROSE, width=2.0)
    for t in (20, 60, 80):
        dot(c, *g(t, HIGH(t)), 0.1, BLUE)
        words(c, g(t, 0)[0] + 0.1, g(0, HIGH(t))[1] + 0.32, f"{HIGH(t):.1f}", pos="right", colour=BLUE)
    dot(c, *g(low[-1][0], 0), 0.1, ROSE)
    words(c, 9.8, g(0, 7.0)[1], ["the best that", "any pump can do"], pos="right", colour=BLUE)
    words(c, *g(5, 5.4), "what is left for a real one", pos="right", colour=ROSE)
    words(c, 9.8, g(0, 1.7)[1], ["here the pump must", "stand below"], pos="right")
    c.arrow((9.75, g(0, 1.4)[1]), (g(91, 0)[0], g(0, 0.35)[1]), color="ink", width=0.7)
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-pump-stands-below", size=(FULL, 3.0), kind="apparatus",
        alt="Two tanks with hot water. On the left the pump stands above the water, its pipe is full of vapour, and a cross marks it. On the right the pump "
            "stands three metres below the tank, its pipe is full of water, and a hook marks it.")
def below(c):
    page(c, FULL, 3.0)
    c.segment((6.73, 0.3), (6.73, 7.2), color=GREY, width=0.6, dash="dashed")
    tank(c, 1.0, 1.0, 3.6, 3.4, 2.9, HEAT, 0.86)
    c.path([(2.3, 1.5), (2.3, 5.3), (4.0, 5.3)], color="ink", width=8)
    c.path([(2.3, 1.52), (2.3, 5.3), (4.0, 5.3)], color="white", width=5.5)
    c.path([(2.3, 1.52), (2.3, 3.1)], color=tint(HEAT, 0.7), width=5.5)
    for x, y in ((2.27, 3.4), (2.33, 3.75), (2.27, 4.1), (2.33, 4.5), (2.27, 4.9), (2.7, 5.33), (3.1, 5.27)):
        dot(c, x, y, 0.055, HEAT, hollow=True)
    pump(c, 4.2, 5.3, 0.5)
    cross(c, 5.5, 5.3, 0.28)
    words(c, 2.65, 4.2, ["vapour,", "no water"], pos="right", colour=HEAT)
    words(c, 2.3, 0.5, "hot water")
    words(c, 3.4, 6.7, "above the tank")
    tank(c, 7.7, 4.4, 10.3, 6.4, 5.9, HEAT, 0.86)
    c.path([(9.0, 4.4), (9.0, 1.4), (10.6, 1.4)], color="ink", width=8)
    c.path([(9.0, 4.5), (9.0, 1.4), (10.6, 1.4)], color=tint(HEAT, 0.7), width=5.5)
    pump(c, 10.8, 1.4, 0.5)
    c.arrow((11.32, 1.4), (12.7, 1.4), color="ink", width=1.6)
    hook(c, 12.0, 2.2, 0.3)
    c.arrow((8.1, 4.4), (8.1, 1.4), color="ink", width=0.8, both=True)
    words(c, 7.95, 2.9, "3 m", pos="left")
    words(c, 9.3, 2.9, ["the column presses", "on the inlet"], pos="right", colour=ROSE)
    words(c, 9.9, 6.95, "in the cellar")


@figure("t2-06-bubbles-collapse", size=(FULL, 3.1), kind="drawing",
        alt="Above, a row of bubbles along a blade: small, larger, largest, dented and gone. The last one shoots a thin jet at the metal, which has holes there. "
            "Below, the pressure along the way: it falls under the vapour pressure, where the bubbles grow, and rises above it, where they fall in.")
def bubbles(c):
    page(c, FULL, 3.1)
    rect(c, 1.4, 4.45, 12.8, 6.9, colour=None, fill=BLUE, k=0.86, width=0, layer=BACK)
    floor = [(1.4, 4.0), (1.4, 4.45), (9.0, 4.45), (9.15, 4.3), (9.3, 4.45), (9.6, 4.2), (9.85, 4.45), (10.2, 4.32), (10.35, 4.45), (12.8, 4.45), (12.8, 4.0)]
    c.path(floor, closed=True, color=GREY, width=1.0, fill=tint(GREY, 0.5))
    words(c, 1.6, 6.5, "water", pos="right", colour=BLUE)
    c.arrow((3.0, 6.5), (5.2, 6.5), color=BLUE, width=1.6)
    for x, r in ((3.4, 0.10), (4.7, 0.28), (6.3, 0.55), (7.9, 0.42)):
        c.circle((x, 4.62 + r), r, fill="white", color=BLUE, width=1.3)
    x, y, r = 9.5, 5.0, 0.36
    pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(115, 426, 5)]
    c.path(pts + [(x + 0.06, y - 0.1), (x - 0.06, y - 0.1)], closed=True, color=BLUE, width=1.3, fill="white")
    c.arrow((x, 5.95), (x, 4.5), color=HEAT, width=1.6)
    words(c, 9.85, 5.95, ["a thin jet", "hits the metal"], pos="right", colour=HEAT)
    words(c, 11.7, 4.2, "metal")
    g = graph(c, (1.4, 0.9, 12.8, 3.1), (0, 11.4), (0, 1), [], [], "", "pressure")
    f = lambda s: 0.75 - 0.55 * math.exp(-(((s - 3.6) / (1.9 if s < 3.6 else 2.6)) ** 2))   # noqa: E731
    c.path([g(11.2 * k / 80, f(11.2 * k / 80)) for k in range(81)], color=ROSE, width=2.0)
    c.segment(g(0, 0.42), g(11.2, 0.42), color=HEAT, width=1.1, dash="dashed")
    words(c, *g(11.1, 0.28), "vapour pressure", pos="left", colour=HEAT)
    words(c, *g(3.6, 0.55), "they grow")
    words(c, *g(7.7, 0.95), "they fall in", pos="right")
    words(c, 7.1, 0.4, "way along the blade")


assert [round(HIGH(t), 1) for t in (0, 20, 60, 80)] == [10.3, 10.1, 8.4, 5.7]
