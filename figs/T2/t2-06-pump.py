"""T2, Chapter 6, the pictures of the third section: inside a pump, the measured pump, and the two curves that agree."""

from _t2_06 import (AMBER, BACK, BLUE, FILL, FULL, G, GREEN, GREY, HEAT, MAIN, RHO, ROSE, dot, graph, math, page, pump, rect, says, tank, tint, words)

from chb.figlib import figure

PUMP = lambda v, n=1.0: 32 * n * n - 0.08 * v * v                      # noqa: E731  head in m, flow in m³/h
PIPE = lambda v, c=0.12, z=12: z + c * v * v                           # noqa: E731
# Baloni and others 2025, read from the printed pictures: flow and head coefficient, flow coefficient and efficiency in per cent
HEAD = ((0, 1.06), (0.05, 1.03), (0.09, 0.99), (0.11, 0.95), (0.135, 0.90), (0.163, 0.83), (0.187, 0.75), (0.21, 0.685), (0.229, 0.61), (0.24, 0.51), (0.248, 0.44),
        (0.253, 0.365), (0.257, 0.30), (0.26, 0.235))
GOOD = ((0.0248, 24.4), (0.0417, 36.3), (0.060, 46.9), (0.083, 53.8), (0.163, 65.7), (0.1876, 62.6), (0.209, 59.7), (0.24, 49.3), (0.248, 42.6), (0.253, 35.7),
        (0.2575, 30.7), (0.26, 24))
BEST = (0.163, 0.83, 65.7)


def curve(c, g, f, a, b, colour, width=2.0, dash="solid"):
    c.path([g(a + (b - a) * k / 60, f(a + (b - a) * k / 60)) for k in range(61)], color=colour, width=width, dash=dash)


@figure("t2-06-inside-a-pump", size=(FULL, 3.2), kind="apparatus",
        alt="A centrifugal pump, cut open. A wheel with six curved blades turns in a round house. Water comes in at the eye in the middle and "
            "goes out along the blades. The channel around the wheel gets wider and wider and ends in the outlet at the top.")
def inside(c):
    page(c, FULL, 3.2)
    x, y, r = 5.6, 3.7, 1.95
    spiral = [(x + (2.1 + 1.05 * k / 90) * math.cos(math.pi * 2 * k / 90), y + (2.1 + 1.05 * k / 90) * math.sin(math.pi * 2 * k / 90)) for k in range(91)]
    # the channel gets wider the way the wheel turns and ends in the outlet on the right
    body = spiral + [(x + 3.15, 7.7), (x + 2.1, 7.7), (x + 2.1, y)]
    c.path(body, closed=True, color=None, fill=tint(BLUE, 0.80), layer=BACK)
    c.path(spiral + [(x + 3.15, 7.7)], color="ink", width=2.2)
    c.path([(x + 2.1, 7.7), (x + 2.1, y)], color="ink", width=2.2)
    c.circle((x, y), r, fill=tint(BLUE, 0.88), color=GREY, width=0.9, layer=FILL)
    for k in range(6):
        a0 = k * math.pi / 3
        c.path([(x + (0.62 + 1.3 * t / 20) * math.cos(a0 - 1.0 * t / 20), y + (0.62 + 1.3 * t / 20) * math.sin(a0 - 1.0 * t / 20)) for t in range(21)], color="ink", width=2.6)
        c.path([(x + (0.75 + 1.05 * t / 20) * math.cos(a0 + 0.5 - 0.8 * t / 20), y + (0.75 + 1.05 * t / 20) * math.sin(a0 + 0.5 - 0.8 * t / 20)) for t in range(21)],
               color=BLUE, width=1.1, arrow="->")
    c.circle((x, y), 0.55, fill="white", color="ink", width=1.4, layer=MAIN)
    dot(c, x, y, 0.13, BLUE)
    c.circle((x, y), 0.34, fill=None, color=BLUE, width=0.9)
    c.path([(x + 2.55 * math.cos(math.radians(a)), y + 2.38 * math.sin(math.radians(a))) for a in range(265, 325, 2)], color=BLUE, width=1.4, arrow="->")
    c.path([(x + 2.28 * math.cos(math.radians(a)), y + 2.20 * math.sin(math.radians(a))) for a in range(115, 165, 2)], color=BLUE, width=1.4, arrow="->")
    c.arrow((x + 2.62, 4.4), (x + 2.62, 7.5), color=BLUE, width=2.2)
    words(c, 9.1, 7.0, ["out, slow and", "with much pressure"], pos="right", colour=BLUE)
    words(c, 9.3, 3.0, ["here the channel is widest:", "speed becomes pressure"], pos="right")
    words(c, 0.2, 5.9, ["the wheel", "throws the water", "outward"], pos="right")
    c.arrow((2.75, 5.6), (4.45, 4.9), color="ink", width=0.7)
    words(c, 0.2, 1.3, ["in: at the eye", "in the middle"], pos="right", colour=BLUE)
    c.arrow((2.5, 1.45), (5.2, 3.35), color=BLUE, width=0.8)


def between(points, x):
    for (a, p), (b, q) in zip(points, points[1:]):
        if a <= x <= b:
            return p + (q - p) * (x - a) / (b - a)
    raise ValueError(x)


@figure("t2-06-pump-curve-measured", size=(FULL, 3.2), kind="graph",
        alt="Three rows of points against the flow, each as a share of the best point. The head falls from 1.28 slowly and then steeply. The "
            "efficiency rises to 1 at the best flow and falls again. The power rises from about a half to 1.2 and then falls a little.")
def measured(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.5, 1.4, 10.4, 7.0), (0, 1.7), (0, 1.4), [0, 0.5, 1, 1.5], [0, 0.5, 1], "flow, as a share of the best", "as a share of the best point")
    c.segment(g(1, 0), g(1, 1.4), color=GREY, width=0.8, dash="dashed")
    rows = (([(a / BEST[0], b / BEST[1]) for a, b in HEAD], ROSE, "head"), ([(a / BEST[0], b / BEST[2]) for a, b in GOOD], GREEN, "efficiency"),
            ([(a / BEST[0], a * between(HEAD, a) / b * BEST[2] / BEST[0] / BEST[1]) for a, b in GOOD], AMBER, "power"))
    for pts, col, _ in rows:
        c.path([g(a, b) for a, b in pts], color=tint(col, 0.35), width=0.9)
        for a, b in pts:
            dot(c, *g(a, b), 0.075, col)
    for k, (_, col, name) in enumerate(rows):
        dot(c, 10.9, 5.6 - 0.6 * k, 0.09, col)
        words(c, 11.15, 5.6 - 0.6 * k, name, pos="right", colour=col)
    words(c, *g(1.03, 0.13), "best point", pos="right")
    says(c, 13.2, 0.25, "measured")


@figure("t2-06-two-curves-agree", size=(FULL, 3.0), kind="graph",
        alt="Head against flow. The curve of the pump falls from 32 metres. The curve of the pipe begins at 12 metres and rises. They cross at 10 "
            "cubic metres in an hour and 24 metres. Beside it a pump that lifts water into a tank.")
def agree(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.4, 1.4, 8.8, 6.5), (0, 16), (0, 36), [0, 5, 10, 15], [0, 12, 24, 32], "flow in m³/h", "head in m")
    curve(c, g, PUMP, 0, 16, ROSE)
    curve(c, g, PIPE, 0, 14, BLUE)
    c.path([g(10, 0), g(10, 24), g(0, 24)], color=GREY, width=0.9, dash="dashed")
    dot(c, *g(10, 24), 0.13)
    words(c, *g(2.0, 34.0), "what the pump gives", pos="right", colour=ROSE)
    words(c, *g(0.7, 9.8), "what the pipe asks for", pos="right", colour=BLUE)
    words(c, *g(10.6, 24.0), "here they agree", pos="right")
    tank(c, 10.9, 4.6, 12.9, 6.2, 5.8)
    c.path([(10.35, 1.8), (10.5, 1.8), (10.5, 5.2), (10.9, 5.2)], color=BLUE, width=4)
    pump(c, 10.0, 1.8, 0.4)
    c.arrow((11.9, 1.8), (11.9, 4.5), color="ink", width=0.8, both=True)
    c.segment((10.7, 1.8), (12.3, 1.8), color=GREY, width=0.6, dash="dashed")
    words(c, 12.05, 3.1, "12 m", pos="right")
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-check-new-point", size=(FULL, 2.9), kind="graph",
        alt="The curve of the pump and the curve of the pipe with their old point. Three letters: A on the pump curve, a little up and to the left "
            "of the old point, B lower on the curve of the pipe, C above the old point and off both curves.")
def new(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.6, 1.4, 10.2, 6.3), (0, 16), (0, 36), [0, 5, 10, 15], [0, 10, 20, 30], "flow in m³/h", "head in m")
    curve(c, g, PUMP, 0, 16, ROSE)
    curve(c, g, PIPE, 0, 14, BLUE)
    dot(c, *g(10, 24), 0.12)
    words(c, *g(10.5, 23.9), "the old point", pos="right")
    a = math.sqrt(16 / 0.20)
    for v, h, t, dx, dy in ((a, PUMP(a), "A", -0.05, -0.4), (7.2, PIPE(7.2), "B", 0.1, -0.4), (10, 29.6, "C", 0, 0.4)):
        dot(c, *g(v, h), 0.11, "ink", hollow=True)
        words(c, g(v, h)[0] + dx, g(v, h)[1] + dy, t)
    words(c, 10.4, g(0, 11)[1], "pump", pos="right", colour=ROSE)
    words(c, 10.4, g(0, 34)[1], "pipe, before", pos="right", colour=BLUE)
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-valve-or-slower", size=(FULL, 3.1), kind="graph",
        alt="Two graphs of head against flow with the same flow of 6.3 cubic metres in an hour. On the left the pump gives 28.8 metres and the pipe "
            "needs 16.8; the hatched box between them is lost in the valve. On the right the slower pump gives just 16.8 metres.")
def slower(c):
    page(c, FULL, 3.1)
    q = 6.3
    need, give = PIPE(q), PUMP(q)
    n = math.sqrt((need + 0.08 * q * q) / 32)
    assert round(n, 2) == 0.79 and round(give, 1) == 28.8 and round(need, 1) == 16.8
    for x0, title in ((1.3, "the valve is turned"), (8.0, "the wheel turns slower")):
        left = x0 < 2
        g = graph(c, (x0, 1.4, x0 + 5.0, 6.1), (0, 14), (0, 36), [0, 5, 10], [0, 10, 20, 30], "flow in m³/h", "head in m" if left else "")
        words(c, x0 + 2.6, 7.2, title)
        curve(c, g, PUMP, 0, 14, ROSE if left else tint(ROSE, 0.6), 1.8 if left else 1.0)
        curve(c, g, PIPE, 0, 13.6, BLUE, 1.8)
        (ax, ay), (bx, by) = g(0, 0), g(q, need)
        rect(c, ax, ay, bx, by, colour=None, fill=BLUE, k=0.75, width=0, layer=BACK)
        if left:
            top = g(0, give)[1]
            rect(c, ax, by, bx, top, colour=HEAT, fill=HEAT, k=0.85, width=0.8, layer=BACK)
            w, h, s = bx - ax, top - by, 0.2
            while s < w + h:
                c.segment((ax + min(s, w), by + max(s - w, 0)), (ax + max(s - h, 0), by + min(s, h)), color=tint(HEAT, 0.45), width=0.5)
                s += 0.2
            curve(c, g, lambda v: PIPE(v, (give - 12) / q / q), 0, 7.3, GREY, 1.0, "dashed")
            dot(c, bx, top, 0.12)
            words(c, *g(2.4, 25.2), ["lost in", "the valve"], colour=HEAT)
        else:
            curve(c, g, lambda v: PUMP(v, n), 0, 14, ROSE, 1.8)
            dot(c, bx, by, 0.12)
            words(c, *g(5.6, 32.5), "full speed", pos="right", colour=GREY)
        words(c, (ax + bx) / 2, (ay + by) / 2, ["what the", "water needs"], colour=BLUE)
        words(c, bx + 0.12, ay + 0.3, "6.3", pos="right")
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-two-pumps", size=(FULL, 3.2), kind="graph",
        alt="Head against flow for one pump, for two one after the other and for two side by side, with the curve of the pipe. The three points lie at "
            "10, 13.6 and 12.0 cubic metres in an hour.")
def two(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.5, 1.4, 9.7, 7.1), (0, 20), (0, 68), [0, 5, 10, 15, 20], [0, 20, 40, 60], "flow in m³/h", "head in m")
    curve(c, g, PUMP, 0, 20, ROSE)
    curve(c, g, lambda v: 64 - 0.16 * v * v, 0, 20, AMBER)
    curve(c, g, lambda v: 32 - 0.02 * v * v, 0, 20, GREEN)
    curve(c, g, PIPE, 0, 20, BLUE)
    one, row, side = 10.0, math.sqrt(52 / 0.28), math.sqrt(20 / 0.14)
    assert round(row, 1) == 13.6 and round(side, 1) == 12.0 and round(RHO * G) == 9792
    for v, t, dx, dy in ((one, "10", -0.05, -0.42), (side, "12.0", 0.15, -0.42), (row, "13.6", 0.55, 0.05)):
        dot(c, *g(v, PIPE(v)), 0.12)
        words(c, g(v, PIPE(v))[0] + dx, g(v, PIPE(v))[1] + dy, t)
    words(c, g(3.0, 0)[0], g(0, 65)[1], "one after the other", pos="right", colour=AMBER)
    words(c, 9.9, g(0, 60)[1], "pipe", pos="right", colour=BLUE)
    words(c, 9.9, g(0, 24)[1], "side by side", pos="right", colour=GREEN)
    words(c, 9.9, g(0, 2)[1], "one pump", pos="right", colour=ROSE)
    says(c, 13.2, 0.25, "computed")
