"""Q1, Chapter 3, fig:ope-share-as-an-area. The parabola of the box times levels 1, 2 and 3; the areas are the shares."""

from _q1_03 import INK, W95, graph, hard, line, math, np, page, psi, text, wave

from chb.figlib import figure

H = 2.25
P = lambda x: math.sqrt(30) * x * (1 - x)
us = np.linspace(0, 1, 100001)
AREA = [sum(P(u) * psi(j, u) for u in us) * 1e-5 for j in (1, 2, 3)]
assert [f"{a:.5f}" for a in (AREA[0], abs(AREA[1]), AREA[2])] == ["0.99928", "0.00000", "0.03701"]


@figure("q1-03-share-as-an-area", size=(W95, H), kind="graph",
        alt="Three boxes, each with a product curve. With level 1 the curve is one high hill. With level 2 it has a hill and a valley of the same size. With level 3 it has a small hill, a deep valley and a small hill, and "
            "hills and valley nearly cancel.")
def share(c):
    page(c, W95, H)
    for i, j in enumerate((1, 2, 3)):
        x0 = 0.3 + 4.3 * i
        x1 = x0 + 3.62
        base = 2.75
        text(c, (x0 + x1) / 2, 5.3, f"parabola times level {j}", INK)
        hard(c, x0, x1, 0.95, 4.95, w=0.12)
        line(c, x0, x1, base)
        wave(c, graph(lambda u: P(u) * psi(j, u), x0, x1, base, 0.82, 241), base)
        text(c, (x0 + x1) / 2, 0.45, ("area 0.99928", "area 0", "area 0.03701")[i], INK)
