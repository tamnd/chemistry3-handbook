"""Q1, Chapter 3, fig:ope-real-wave-stands. A wave to the right plus a wave to the left is a sine with hills in its square; one wave has a flat square."""

from _q1_03 import INK, SQUARE, W95, cloud, graph, hand, line, math, page, text, wave

from chb.figlib import figure

H = 2.5
TURNS = 1.0


@figure("q1-03-real-wave-stands", size=(W95, H), kind="graph",
        alt="Three columns. A row of hands that turn against the clock from left to right, with a flat square under it. A row of hands that turn with the clock, with a flat square under it. After an equals sign a sine with a "
            "hill and a valley, and under it a square with two hills.")
def stands(c):
    page(c, W95, H)
    w = 3.3
    for i, s in enumerate((1, -1)):
        x0 = 0.35 + 4.45 * i
        for k in range(7):
            hand(c, x0 + 0.25 + (w - 0.5) * k / 6, 4.2, 0.24, (0 if s > 0 else 180) + s * 360 * TURNS * k / 6 - 90, ring=False)
            c.circle((x0 + 0.25 + (w - 0.5) * k / 6, 4.2), 0.24, n=36, color="light", width=0.5)
        c.arrow((x0 + w / 2 - s * 0.6, 5.15), (x0 + w / 2 + s * 0.6, 5.15), color=INK, width=1.2)
        text(c, x0 + w / 2, 5.6, ("a wave to the right", "a wave to the left")[i], INK)
        line(c, x0, x0 + w, 1.2)
        cloud(c, lambda u: 1.0, x0, x0 + w, 1.2, 0.75)
    text(c, 4.23, 4.2, "+", INK, size="large")
    text(c, 8.68, 4.2, "=", INK, size="large")
    x0 = 9.2
    line(c, x0, x0 + w, 4.2)
    wave(c, graph(lambda u: math.sin(2 * math.pi * TURNS * u), x0, x0 + w, 4.2, 0.85), 4.2)
    text(c, x0 + w / 2, 5.6, "a sine", INK)
    line(c, x0, x0 + w, 1.2)
    cloud(c, lambda u: 2 * math.sin(2 * math.pi * TURNS * u) ** 2, x0, x0 + w, 1.2, 0.75)
    text(c, 4.23, 2.75, "and their squares", SQUARE)
    text(c, 2.0, 0.6, "flat", SQUARE)
    text(c, 6.45, 0.6, "flat", SQUARE)
    text(c, x0 + w / 2, 0.6, "hills and nodes", SQUARE)
