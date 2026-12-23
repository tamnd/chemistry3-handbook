"""A2, Chapter 3, fig:twp-lab-hundred. What a hundred pairs of cards should give, with one spread up and down, one simulated game, and real chlorine."""

from _a2_03 import CL, FULL, INK, MASS, STRUT, cross, draws, figure, math, page, shares, tint


@figure("a2-03-lab-hundred-draws", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three bars for 70, 72 and 74 with 56, 38 and 6 pairs. A line on each bar goes 5, 5 and 2.4 up and down. A filled "
            "dot for one simulated game and a cross for real chlorine at 57, 37 and 6 lie near the top of each bar.")
def lab_hundred_draws(c):
    page(c, FULL, 2.7)
    x0, y0, high = 1.2, 1.3, 4.9
    c.segment((x0, y0), (9.2, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y0 + high), color="ink", width=0.8)
    up = lambda v: y0 + high * v / 70
    for v in range(0, 71, 10):
        c.tick((x0, up(v)), (1, 0), length=5)
        c.text((x0 - 0.15, up(v)), STRUT + str(v), pos="left", gap=0, color="mutedtext")
    game = draws(7, 100, 0.25)
    for k, (p, real) in enumerate(zip(shares(0.25, 0.25), shares(CL, CL), strict=True)):
        x, v, sd = x0 + 1.4 + 2.6 * k, 100 * p, 10 * math.sqrt(p * (1 - p))
        c.polygon([(x - 0.75, y0), (x + 0.75, y0), (x + 0.75, up(v)), (x - 0.75, up(v))], color="ink", width=0.8, fill=tint(MASS, 0.7))
        c.segment((x, up(v - sd)), (x, up(v + sd)), color="ink", width=1.4)
        for d in (-sd, sd):
            c.segment((x - 0.16, up(v + d)), (x + 0.16, up(v + d)), color="ink", width=1.4)
        c.circle((x - 0.45, up(game[k])), 0.1, color=INK, fill=INK)
        cross(c, x + 0.45, up(100 * real), 0.11, INK, 1.5)
        c.text((x, y0 - 0.38), STRUT + str(70 + 2 * k))
    c.text((x0 + 4.0, 0.35), STRUT + "sum of the two cards")
    c.text((0.1, y0 + high + 0.33), STRUT + "pairs of 100", pos="right", gap=0)
    c.polygon([(9.75, 5.0), (10.2, 5.0), (10.2, 5.3), (9.75, 5.3)], color="ink", width=0.8, fill=tint(MASS, 0.7))
    c.text((10.45, 5.15), STRUT + "computed", pos="right", gap=0)
    c.segment((9.97, 4.3), (9.97, 4.75), color="ink", width=1.4)
    c.text((10.45, 4.52), STRUT + "one spread", pos="right", gap=0)
    c.circle((9.97, 3.9), 0.1, color=INK, fill=INK)
    c.text((10.45, 3.9), STRUT + "simulated game", pos="right", gap=0)
    cross(c, 9.97, 3.28, 0.11, INK, 1.5)
    c.text((10.45, 3.28), STRUT + "real chlorine", pos="right", gap=0)
