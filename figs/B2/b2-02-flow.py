"""B2, Chapter 2: the tub and the jar, a level that moves, a model cell that is cut off, and the lab with three boxes."""

from _b2_02 import (
    FULL, GREY, INK, PRODUCT, QUOTIENT, REST, START, THIRD, WATER, WRONG, Plot, card, figure, math, model, near, page, rect, slope, tint, tub, words,
)

BLUE = "#2563EB"
DRAIN, LITRES = 0.5, 5.0                 # litres per minute for 1 cm, and litres for 1 cm


@figure("b2-02-tub-and-jar", size=(FULL, 2.7), kind="drawing",
        alt="Left: a tub with an open tap, 6 litres per minute in, and an open drain, 6 litres per minute out. The level is at 12 centimetres. Right: a jar with a lid. Nothing goes in and nothing goes out.")
def both(c):
    page(c, FULL, 2.7)
    near(6 / DRAIN, 12, 0)
    hole = tub(c, 0.7, 1.35, 6.4, 3.0, 1.6)
    rect(c, 1.2, 5.45, 2.5, 5.75, tint(GREY, 0.5), GREY)
    rect(c, 2.2, 5.05, 2.5, 5.45, tint(GREY, 0.5), GREY)
    rect(c, 1.6, 5.75, 1.85, 6.15, tint(GREY, 0.5), GREY)
    c.segment((2.35, 5.0), (2.35, 2.95), color=WATER, width=5.0)
    c.segment((hole, 1.3), (hole, 0.45), color=WATER, width=5.0)
    words(c, 2.75, 4.9, "in: 6 L/min", BLUE, pos="right")
    words(c, hole - 0.35, 0.6, "out: 6 L/min", BLUE, pos="left")
    c.arrow((4.6, 1.42), (4.6, 2.9), color=INK, width=1.1, both=True)
    words(c, 4.75, 2.15, "12 cm", pos="right")
    words(c, 3.9, 6.45, "a steady flow", QUOTIENT, size="Large")
    x0, x1, y = 9.4, 12.2, 1.35
    rect(c, x0, y, x1, y + 1.6, tint(WATER, 0.6), None)
    c.segment((x0, y + 1.6), (x1, y + 1.6), color=BLUE, width=1.2)
    c.path([(x0, y + 3.2), (x0, y), (x1, y), (x1, y + 3.2)], color=INK, width=1.8)
    rect(c, x0 - 0.15, y + 3.2, x1 + 0.15, y + 3.6, tint(GREY, 0.4), INK, 1.2)
    words(c, 10.8, 6.45, "at rest", REST, size="Large")
    words(c, 10.8, 0.6, "nothing in, nothing out", GREY)


def climb(t, a=6.0, b=9.0):
    """The level of the tub t minutes after the tap went from a to b litres per minute."""
    return (b - (b - a) * math.exp(-t * DRAIN / LITRES)) / DRAIN if t > 0 else a / DRAIN


@figure("b2-02-level-of-the-tub", size=(FULL, 3.3), kind="graph",
        alt="Two plots under each other against the time from minus 10 to 50 minutes. Above: the level is 12 centimetres, climbs after time 0 and comes near to 18. Below: the inflow jumps from 6 to 9 litres per minute, the outflow follows slowly and reaches 9 too.")
def level(c):
    page(c, FULL, 3.3)
    near(climb(10), 15.8, 1)
    ts = [-10 + 0.5 * k for k in range(121)]
    p = Plot(c, (1.5, 4.5, 11.3, 7.45), (-10, 50), (0, 20))
    p.axes((), (0, 6, 12, 18), "", "level, cm")
    p.level(18)
    p.points(ts, [climb(t) for t in ts], BLUE, 2.2)
    p.text(50.8, 18, "18 cm", GREY, pos="right")
    p.upright(0)
    p.text(0.8, 3, "the tap is opened more", GREY, pos="right")
    q = Plot(c, (1.5, 1.25, 11.3, 3.6), (-10, 50), (0, 10))
    q.axes((-10, 0, 10, 20, 30, 40, 50), (0, 3, 6, 9), "time, min", "flow, L/min")
    q.upright(0)
    q.points([-10, 0, 0, 50], [6, 6, 9, 9], QUOTIENT, 1.8)
    q.points(ts, [DRAIN * climb(t) for t in ts], PRODUCT, 1.8, "dashed")
    q.text(50.8, 9.6, "inflow", QUOTIENT, pos="right")
    q.text(50.8, 7.4, "outflow", PRODUCT, pos="right")


K1, K2, FAST1, FAST2, FEED, EXIT = 0.5, 4.0, 0.2, 0.6, 0.06, 0.6     # the invented model cell: mmol/L and minutes


def cut_off(end=20.0, dt=0.01):
    """The model cell after the cut: a list of (time, A, B, C)."""
    a, b, d = 0.55, 0.125, 0.10
    near(FAST1 * (a - b / K1), FEED, 6)
    near(FAST2 * (b - d / K2), FEED, 6)
    near(EXIT * d, FEED, 6)
    out = [(0.0, a, b, d)]
    for k in range(round(end / dt)):
        v, w = FAST1 * (a - b / K1), FAST2 * (b - d / K2)
        a, b, d = a - v * dt, b + (v - w) * dt, d + w * dt
        out.append(((k + 1) * dt, a, b, d))
    return out[::10]


@figure("b2-02-cell-that-is-cut-off", size=(FULL, 3.5), kind="graph",
        alt="Two plots under each other against the time from minus 5 to 20 minutes. Above: A 0.55, B 0.13 and C 0.10 millimoles per litre stand still until time 0, then A falls to 0.22, B to 0.11 and C rises to 0.44. Below: the two values of delta G stand at minus 2.0 and minus 4.2 kilojoules per mole and go to zero after the cut.")
def cut(c):
    page(c, FULL, 3.5)
    run = cut_off()
    for got, want in zip(run[-1][1:], (0.22, 0.11, 0.44), strict=True):
        assert abs(got - want) < 0.012, (got, want)
    g1, g2 = [slope(0, b / a / K1) for _, a, b, _ in run], [slope(0, d / b / K2) for *_, b, d in run]
    near(g1[0], -2.0, 1)
    near(g2[0], -4.2, 1)
    ts = [-5.0] + [r[0] for r in run]
    p = Plot(c, (1.5, 4.55, 12.2, 7.95), (-5, 20), (0, 0.6))
    p.axes((), (0, 0.2, 0.4, 0.6), "", "concentration, mmol/L")
    q = Plot(c, (1.5, 1.25, 12.2, 3.65), (-5, 20), (-5, 1))
    q.axes((-5, 0, 5, 10, 15, 20), (-4, -2, 0), "time, min", "slope of the step, kJ/mol")
    for plot in (p, q):
        plot.upright(0, color=WRONG, width=1.2)
    for k, (name, ink) in enumerate((("A", START), ("B", PRODUCT), ("C", THIRD))):
        ys = [run[0][k + 1]] + [r[k + 1] for r in run]
        p.points(ts, ys, ink, 2.0)
        p.text(20.4, ys[-1], name, ink, pos="right")
    p.text(0.4, 0.56, "cut off here", WRONG, pos="right")
    q.level(0, width=0.7, dash="solid")
    q.points(ts, [g1[0], *g1], START, 2.0)
    q.points(ts, [g2[0], *g2], THIRD, 2.0, "dashed")
    q.text(-4.8, -1.35, r"A $\rightarrow$ B", START, pos="right")
    q.text(-4.8, -3.5, r"B $\rightarrow$ C", THIRD, pos="right")
    model(c, 12.2, 8.3, "an invented model, computed")


@figure("b2-02-check-steady-or-rest", size=(FULL, 2.6), kind="graph",
        alt="A graph of three levels against the time from 0 to 30 minutes, with a dashed line at 10. P stays at 4 all the time. Q stays at 6 until 10 minutes and then falls towards zero. R rises from 1 to 3 until 10 minutes and then falls.")
def steady(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.4, 1.25, 12.3, 5.7), (0, 30), (0, 8))
    p.axes((0, 10, 20, 30), (0, 2, 4, 6, 8), "time, min", "level")
    p.upright(10)
    p.text(10.3, 7.6, "supply closed", GREY, pos="right")
    ts = [0.25 * k for k in range(121)]
    rise = [1 + 4 * (1 - math.exp(-t / 14.4)) for t in ts if t <= 10]
    near(rise[-1], 3.0, 1)
    p.points([0, 30], [4, 4], START, 2.2)
    p.points(ts, [6 if t <= 10 else 6 * math.exp(-(t - 10) / 8) for t in ts], PRODUCT, 2.2)
    p.points(ts, rise + [rise[-1] * math.exp(-(t - 10) / 14.4) for t in ts if t > 10], THIRD, 2.2)
    p.text(1.0, 4.45, "P", START)
    p.text(1.0, 6.45, "Q", PRODUCT)
    p.text(1.0, 2.0, "R", THIRD)
    model(c, 12.3, 6.1)


@figure("b2-02-lab-three-boxes", size=(FULL, 2.6), kind="drawing",
        alt="The sheet for the lab: three boxes A, B and C. Thirty squares lie in A. An arrow from A to B says one half, one back from B to A says one quarter, one from B to C says one half. A dashed arrow into A says six new ones, and a dashed arrow out of C says out.")
def sheet(c):
    page(c, FULL, 2.6)
    for x, name, ink in ((2.95, "A", START), (6.75, "B", PRODUCT), (10.55, "C", THIRD)):
        card(c, x - 1.05, 1.9, x + 1.05, 4.9, ink, "white", 1.8)
        words(c, x, 5.3, name, ink, size="Large")
    for k in range(30):
        x, y = 2.18 + 0.385 * (k % 5), 4.55 - 0.46 * (k // 5)
        rect(c, x - 0.13, y - 0.13, x + 0.13, y + 0.13, tint(START, 0.5), START, 0.7)
    for (a, b, y), said, up in (((4.1, 5.6, 3.9), "half", 1), ((5.6, 4.1, 2.7), "a quarter", -1), ((7.9, 9.4, 3.4), "half", 1)):
        c.arrow((a, y), (b, y), color=INK, width=1.8)
        words(c, (a + b) / 2, y + 0.32 * up, said)
    c.arrow((0.3, 3.4), (1.8, 3.4), color=QUOTIENT, width=1.8, dash="dashed")
    c.arrow((11.7, 3.4), (13.2, 3.4), color=QUOTIENT, width=1.8, dash="dashed")
    words(c, 1.02, 3.75, "6 new", QUOTIENT)
    words(c, 12.45, 3.75, "out", QUOTIENT)
    words(c, 6.75, 1.1, "of what lies in the box when the round begins")
    words(c, 6.75, 0.5, "dashed: only in the second run", QUOTIENT)


def whole(x):
    return math.floor(x + 0.5)


def play(open_run, rounds=12):
    """The lab with whole squares: a list of (A, B, C or what has left in this round)."""
    a, b, d = 30, 0, 0
    out = [(a, b, d)]
    for _ in range(rounds):
        x, y, z = whole(a / 2), whole(b / 4), whole(b / 2)
        a, b = a - x + y + (6 if open_run else 0), b + x - y - z
        d = z if open_run else d + z
        out.append((a, b, d))
    return out


@figure("b2-02-lab-boxes-in-time", size=(FULL, 2.8), kind="graph",
        alt="Two graphs of the number of squares against the round from 0 to 12. Left, closed: A falls from 30 to 0, B rises to 15 and falls to 0, C rises to 30. Right, open: A falls from 30 to 18 and stays, B rises to 15 and stays at 12, and what leaves in a round stays at 6.")
def runs(c):
    page(c, FULL, 2.8)
    closed, opened = play(False), play(True)
    assert closed[-1] == (0, 0, 30) and opened[-1] == (18, 12, 6) and closed[4] == (6, 6, 18) and opened[4] == (19, 13, 7)
    for n, (run, name, third) in enumerate(((closed, "closed", "C"), (opened, "open", "leaves"))):
        p = Plot(c, (1.1 + 6.4 * n, 1.25, 6.0 + 6.4 * n, 6.0), (0, 12), (0, 30))
        p.axes((0, 4, 8, 12), (0, 10, 20, 30), "round", "squares")
        words(c, p.frame[2] - 0.1, 6.5, name, INK, pos="left", size="Large")
        for k, ink in enumerate((START, PRODUCT, THIRD)):
            p.points(range(13), [r[k] for r in run], ink, 1.0)
            p.dots(range(13), [r[k] for r in run], 1.9, ink)
        spots = ((2.2, 14.6), (3.2, 4.5), (6.2, 26.5)) if n == 0 else ((9.5, 20.6), (9.5, 14.4), (9.5, 8.6))
        for (x, y), said, ink in zip(spots, ("A", "B", third), (START, PRODUCT, THIRD), strict=True):
            p.text(x, y, said, ink)
