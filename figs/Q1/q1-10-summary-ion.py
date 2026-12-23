"""Q1, Chapter 10, fig:ion-summary. The chapter in four small pictures."""

from _q1_10 import BEST, FULL, GREY, INK, ION, KINETIC, PLUS, POTENTIAL, SQUARE, TOTAL, area, atom, cloud_map, curve, figure, frame, line, np, page, pair, proton, text

H = 3.4
E, EK, EP = curve(0), curve(1), curve(2)
NEW, OLD = ION.cloud("sum", BEST), ION.cloud("half", BEST)


@figure("q1-10-summary-ion", size=(FULL, H), kind="graph",
        alt="Four pictures. One: two dashed atomic functions and their sum with two peaks. Two: a map with more density between the protons and less behind them. Three: the kinetic and the potential energy against the distance, which cross near 3 bohr. Four: the exact curve with its valley, and the curve of the guess above it.")
def summary(c):
    page(c, FULL, H)
    names = ("two functions add", "charge moves to the middle", "two costs", "guess and exact curve")
    for i, name in enumerate(names):
        text(c, 3.4 + 6.75 * (i % 2), (8.25, 3.85)[i // 2], f"{i + 1}  {name}", size="small")
    xs = np.unique(np.concatenate([np.linspace(-4.5, 4.5, 181), [-BEST / 2, BEST / 2]]))
    f = frame(c, (-4.5, 4.5), (0, 0.6), (0.4, 5.0, 6.4, 7.8))
    area(c, [f(-4.5, 0), *[f(x, pair(x, BEST)) for x in xs], f(4.5, 0)], PLUS, 0.85)
    for s in (-1, 1):
        c.path([f(x, atom(x, s * BEST / 2)) for x in xs], color=GREY, width=1.0, dash="dashed")
    c.path([f(x, pair(x, BEST)) for x in xs], color=PLUS, width=1.8)
    c.segment(f(-4.5, 0), f(4.5, 0), color=INK, width=0.6)
    for s in (-1, 1):
        proton(c, *f(s * BEST / 2, 0), 0.1)
    x, y, k, box = 10.15, 6.25, 0.46, (-5, 5, -3.2, 3.2)
    steps = [0.032 / 2**j for j in range(5)]
    cloud_map(c, (x, y), k, lambda z, r: OLD(z, r) - NEW(z, r), levels=steps, color=GREY, dash="dashed", box=box, n=160, width=0.7)
    cloud_map(c, (x, y), k, lambda z, r: NEW(z, r) - OLD(z, r), levels=steps, color=SQUARE, box=box, n=160)
    for s in (-1, 1):
        proton(c, x + s * k * BEST / 2, y, 0.08)
        text(c, x + 2.35 * s, y, "less", "#4B5563", gap=0)
    text(c, x + 0.55, y + 1.15, "more", SQUARE, "right", gap=0)
    g = frame(c, (1, 8), (-0.3, 0.3), (0.6, 0.6, 6.3, 3.4))
    h = frame(c, (1, 8), (-0.13, 0.08), (7.4, 0.6, 13.0, 3.4))
    for q in (g, h):
        c.segment(q(1, 0), q(8, 0), color=GREY, width=0.8, dash="dashed")
        c.path([q(1, q.yr[0]), q(8, q.yr[0])], color=INK, width=0.6, arrow="->")
        c.path([q(1, q.yr[0]), q(1, q.yr[1])], color=INK, width=0.6, arrow="->")
        text(c, *q(8, q.yr[0]), "distance", pos="below left", gap=2)
    line(c, g, lambda r: EK(r) - 0.5, 1, 8, KINETIC, 1.7, n=200)
    line(c, g, lambda r: EP(r) + 1, 1, 8, POTENTIAL, 1.7, n=200)
    text(c, *g(1.75, 0.2), "kinetic", KINETIC, "right", gap=2)
    text(c, *g(2.2, -0.2), "potential", POTENTIAL, "right", gap=2)
    line(c, h, lambda r: E(r) + 0.5, 1, 8, TOTAL, 1.7, n=200)
    line(c, h, lambda r: ION.two(r)[0] + 0.5, 1, 8, PLUS, 1.5, "dashed", 200)
    text(c, *h(3.3, -0.085), "exact", TOTAL, "right", gap=2)
    text(c, *h(1.9, 0.03), "guess", PLUS, "right", gap=2)
