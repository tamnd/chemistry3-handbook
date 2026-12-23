"""Q1, Chapter 2, fig:box-summary-box. The chapter in four pictures: a bend, levels, a tail, a ring."""

from _q1_02 import FULL, INK, KINETIC, MINUS, PLUS, TOTAL, block, hard, math, np, page, text, wave

from chb.figlib import figure

H = 3.6


@figure("q1-02-summary-box", size=(FULL, H), kind="graph",
        alt="Four pictures. One: a wave with arrows that point to the axis, where the curve bends. Two: a box with three levels and their waves with no, one and two nodes. Three: a function that falls in a thin wall and goes on lower. "
            "Four: a ring with one level at zero and two pairs above it.")
def four(c):
    page(c, FULL, H)
    # 1: the bend
    base = 7.0
    c.segment((0.5, base), (6.1, base), color=INK, width=0.6)
    wave(c, [(x, base + 0.95 * math.sin(2 * math.pi * (x - 0.5) / 3.7)) for x in np.linspace(0.5, 6.1, 200)], base)
    for x, s in ((0.5 + 0.925, 1), (0.5 + 2.775, -1), (0.5 + 4.625, 1)):
        c.arrow((x, base + s * 0.9), (x, base + s * 0.25), color=KINETIC, width=1.4)
    text(c, 3.3, 5.35, "the bend tells the energy of motion", INK)
    # 2: the levels
    a, b, y0 = 8.1, 11.9, 5.85
    hard(c, a, b, y0, 8.85, w=0.25)
    for j, y in ((1, y0 + 0.28), (2, y0 + 1.0), (3, y0 + 2.25)):
        c.segment((a, y), (b, y), color=TOTAL, width=0.7)
        wave(c, [(x, y + 0.38 * math.sin(j * math.pi * (x - a) / (b - a))) for x in np.linspace(a, b, 160)], y, width=1.4)
        text(c, b + 0.3, y, str(j), INK, "right", gap=1)
    text(c, (a + b) / 2, 5.35, "a few energies fit", INK)
    # 3: the tail
    base, w0, w1, k = 2.55, 3.0, 3.55, 2 * math.pi / 1.7
    block(c, w0, 1.1, w1, 4.2)
    c.segment((0.5, base), (6.1, base), color=TOTAL, width=0.7)
    wave(c, [(x, base + 1.0 * math.cos(k * (x - w0))) for x in np.linspace(0.5, w0, 160)], base)
    wave(c, [(x, base + 0.3 * math.cos(k * (x - w1))) for x in np.linspace(w1, 6.1, 160)], base)
    wave(c, [(x, base + 0.3 ** ((x - w0) / (w1 - w0))) for x in np.linspace(w0, w1, 40)], base)
    text(c, 3.3, 0.5, "a tail goes through a thin wall", INK)
    # 4: the ring
    for y, xs in ((1.35, (10.0,)), (2.15, (9.05, 10.95)), (4.0, (9.05, 10.95))):
        for x in xs:
            c.segment((x - 0.7, y), (x + 0.7, y), color=TOTAL, width=1.6)
    r = 0.33
    c.circle((11.25, 1.35), r, n=60, color=PLUS, width=1.8)
    for x, t0 in ((9.05, math.pi / 2), (10.95, 0.0)):
        for k2, col, dash in ((0, PLUS, "solid"), (1, MINUS, "dashed")):
            c.path([(x + r * math.cos(t), 2.75 + r * math.sin(t)) for t in np.linspace(t0 + k2 * math.pi, t0 + (k2 + 1) * math.pi, 30)], color=col, width=1.8, dash=dash)
    text(c, 10.0, 0.5, "on a ring they come in pairs", INK)
