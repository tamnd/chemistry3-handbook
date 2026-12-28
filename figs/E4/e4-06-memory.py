"""E4, Chapter 6: crystals that do not turn back, and what can go wrong with a pressure. Tables from data/E4/mineral-energies."""

from _e4_gba import (
    AND,
    BAD,
    CARBON,
    DIAMOND,
    FULL,
    GARNET,
    GREY,
    INK,
    LEAF,
    SHELL,
    WATER,
    Plot,
    bold,
    card,
    figure,
    garnet,
    lines,
    np,
    page,
    pressure,
    ring,
    table,
    way,
    words,
)


@figure("e4-06-diamond-line", size=(FULL, 2.9), aspect="auto", kind="phase-map",
        alt="Temperature from 0 to 1300 °C against pressure from 0 to 7 GPa. The line between graphite below and diamond above rises from 1.5 GPa at 25 °C to 4.4 GPa at 1227 °C. A ring at 950 °C and 4.5 GPa, about 150 km deep below a continent, lies above it. A ring at 25 °C and almost no pressure lies below it: that is a diamond in a jewel.")
def diamond_line(c):
    """E4, Chapter 6, fig:gba-diamond-line."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.5, 1.25, 9.4, 6.6), (0, 1300), (0, 7))
    ts = [float(t) for t in np.linspace(25, 1227, 40)]
    line = [(t, pressure(DIAMOND, t)) for t in ts]
    p.field([(0, 0), (0, line[0][1]), *line, (1300, 4.53), (1300, 0)], "#D9DBDF")
    p.field([(0, line[0][1]), *line, (1300, 4.53), (1300, 7), (0, 7)], "#E3EEF8")
    p.axes((0, 300, 600, 900, 1200), (0, 1, 2, 3, 4, 5, 6, 7), "temperature, °C", "pressure, GPa")
    p.points([t for t, _ in line], [v for _, v in line], width=2.0)
    p.text(350, 5.2, "diamond", color=WATER)
    p.text(900, 1.4, "graphite", color=CARBON)
    p.ring(950, 4.5)
    p.ring(25, 0.06)
    p.line((925, 4.35), (60, 0.25), color=LEAF, width=1.5, dash="dashed")
    lines(c, 9.75, p.at(0, 4.9)[1], ["the ring at 950 °C:", "150 km below", "a continent"])
    lines(c, 9.75, p.at(0, 1.6)[1], ["the ring at 25 °C:", "a diamond on", "your hand"], color=LEAF)


@figure("e4-06-down-fast-up-slow", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A loop on a map of temperature and pressure with four numbered rings. 1, mud at the surface. 2, deep and still fairly cool. 3, the hottest point, where the minerals write the numbers down. 4, on the way up, cooler and with little water. The loop is invented.")
def down_fast_up_slow(c):
    """E4, Chapter 6, fig:gba-down-fast-up-slow."""
    page(c, FULL, 3.0)
    p = Plot(c, (1.5, 1.25, 8.4, 6.8), (0, 800), (0, 1.2))
    p.axes((0, 200, 400, 600, 800), (0, 0.4, 0.8, 1.2), "temperature, °C", "pressure, GPa")
    knots = [(20, 0.0), (150, 0.42), (330, 0.85), (500, 1.04), (610, 1.0), (650, 0.895), (640, 0.7), (560, 0.42), (400, 0.2), (200, 0.07), (40, 0.0)]
    out = []
    ext = [knots[0], *knots, knots[-1]]
    for i in range(1, len(ext) - 2):
        q = [np.array(v) for v in ext[i - 1:i + 3]]
        for s in np.linspace(0, 1, 9)[:-1]:
            out.append(tuple(0.5 * (2 * q[1] + (q[2] - q[0]) * s + (2 * q[0] - 5 * q[1] + 4 * q[2] - q[3]) * s ** 2 + (3 * q[1] - q[0] - 3 * q[2] + q[3]) * s ** 3)))
    down = [v for v in out if out.index(v) <= 40]
    up = [v for v in out if out.index(v) >= 40]
    p.points([t for t, _ in down], [max(v, 0) for _, v in down], color=WATER, width=2.2)
    p.points([t for t, _ in up], [max(v, 0) for _, v in up], color=GARNET, width=2.2)
    for n, (x, y), dx, dy in ((1, (20, 0.0), 0.35, 0.3), (2, (330, 0.85), -0.35, 0.25), (3, (650, 0.895), 0.35, 0.1), (4, (400, 0.2), 0.1, -0.35)):
        u, v = p.at(x, y)
        ring(c, (u, v))
        bold(c, u + dx, v + dy, str(n))
    for y, n, t, color in ((6.4, 1, ["mud at the surface"], INK), (5.55, 2, ["deep, not yet hot"], WATER), (4.7, 3, ["hottest: the minerals", "write the numbers"], GARNET), (3.4, 4, ["on the way up: cooler,", "little water, little", "is written again"], INK)):
        bold(c, 8.8, y, str(n), color=color)
        lines(c, 9.15, y, t, color=color)
    words(c, 9.15, 1.4, "invented loop", pos="right", color=GREY)


@figure("e4-06-check-does-it-remember", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three invented rocks as cards. U: hot for 5 million years, then quickly to the surface, dry. V: hot, then a slow way up with much water in its cracks. W: 150 °C for 100 years.")
def check_does_it_remember(c):
    """E4, Chapter 6, fig:gba-check-does-it-remember."""
    page(c, FULL, 1.75)
    for i, (name, text) in enumerate((("U", ["650 °C for", "5 million years,", "a fast, dry way up"]), ("V", ["650 °C, then a slow", "way up with water", "in every crack"]), ("W", ["150 °C, dry,", "for 100 years"]))):
        x = 0.1 + 4.46 * i
        card(c, x, 0.2, x + 4.3, 4.2, color=GREY)
        garnet(c, x + 0.75, 3.55, 0.36)
        bold(c, x + 1.4, 3.55, name, pos="right")
        lines(c, x + 0.3, 2.45, text, step=0.6)


@figure("e4-06-what-can-go-wrong", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Five things that can go wrong. Grains that did not grow together, a rim that changed later, a garnet that is no ideal mixture, a table with a doubt, and a squeeze that is not only the weight above. For each one stands how we look for it.")
def what_can_go_wrong(c):
    """E4, Chapter 6, fig:gba-what-can-go-wrong."""
    page(c, FULL, 2.6)
    table(c, 0.1, 6.35, (6.4, 6.8), [
        ["what can go wrong", "how we look for it"],
        ["the grains did not grow together", "do they touch, without a rim between?"],
        ["the rim changed on the way up", "measure from the core to the rim"],
        ["the garnet is not an ideal mixture", "try garnets made at a known pressure"],
        ["the energies carry a doubt", "say the pressure with its give or take"],
        ["the squeeze was not only weight", "compare with rocks close by"],
    ], step=0.98)


@figure("e4-06-problem-shell-and-stone", size=(FULL, 2.4), aspect="auto", kind="phase-map",
        alt="Temperature from 0 to 450 °C against pressure from 0 to 1.4 GPa. The line between calcite below and aragonite above rises from 0.40 GPa at 25 °C to 1.15 GPa at 427 °C. A ring at 20 °C near zero pressure is a shell on a beach.")
def shell_and_stone(c):
    """E4, Chapter 6, fig:gba-problem-shell-and-stone."""
    page(c, FULL, 2.4)
    p = Plot(c, (1.5, 1.25, 9.4, 5.35), (0, 450), (0, 1.4))
    ts = [float(t) for t in np.linspace(25, 427, 30)]
    p.axes((0, 100, 200, 300, 400), (0, 0.4, 0.8, 1.2), "temperature, °C", "pressure, GPa")
    p.points(ts, [pressure(SHELL, t) for t in ts], width=1.9)
    p.text(120, 1.0, "aragonite", color=AND)
    p.text(300, 0.35, "calcite", color=GREY)
    p.ring(20, 0.03, color=BAD)
    lines(c, 9.75, 2.4, ["the red ring:", "a shell on", "a beach"], color=BAD)
