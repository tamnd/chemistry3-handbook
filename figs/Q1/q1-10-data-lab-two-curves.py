"""Q1, Chapter 10, fig:ion-lab-curves. The table of the lab as curves, and the kinetic energy from the slopes."""

from _q1_10 import FULL, GREY, ION, KINETIC, PLUS, TOTAL, curve, figure, frame, level_axis, line, page, text, upright

H = 3.2
E, EK = curve(), curve(1)
ROWS = {float(r["R_bohr"]): round(float(r["E_g"]), 5) for r in ION.table("curves")}
SHOWN = [1, 1.25, 1.5, 1.75, 2, 2.25, 2.5, 3, 4, 5, 6]
SLOPES = {}
for a, b, d in zip(SHOWN, SHOWN[1:], SHOWN[2:]):
    if abs((b - a) - (d - b)) < 1e-9:
        SLOPES[b] = -ROWS[b] - b * (ROWS[d] - ROWS[a]) / (d - a)
assert {k: round(v, 3) for k, v in SLOPES.items()} == {1.25: 0.868, 1.5: 0.753, 1.75: 0.670, 2: 0.608, 2.25: 0.560, 4: 0.440, 5: 0.439}


@figure("q1-10-data-lab-two-curves", size=(FULL, H), kind="graph",
        alt="Left, energy against distance: eleven points on the exact curve with its valley at 2 bohr, and the curve of two unchanged functions above it. Right, the kinetic energy: seven points from the slopes close to a falling red line, which crosses 0.5 near 2.7 bohr and stays below it.")
def curves(c):
    page(c, FULL, H)
    f = frame(c, (0.8, 6.2), (-0.65, -0.25), (1.35, 1.1, 6.4, 6.9))
    upright(c, f, (-0.6, -0.5, -0.4, -0.3), name="E")
    level_axis(c, f, range(1, 5))
    c.segment(f(0.8, -0.5), f(6.2, -0.5), color=GREY, width=0.8, dash="dashed")
    line(c, f, E, 1, 6.2, TOTAL, 1.4, n=200)
    line(c, f, lambda r: ION.two(r)[0], 0.9, 6.2, PLUS, 1.4, "dashed", 200)
    for r in SHOWN:
        c.point(f(r, ROWS[r]), color=TOTAL, r=2.2)
    text(c, *f(2.8, -0.61), "exact", TOTAL, "right", gap=2)
    text(c, *f(1.5, -0.42), "two unchanged", PLUS, "right", gap=4)
    text(c, *f(1.5, -0.45), "functions", PLUS, "right", gap=4)
    g = frame(c, (0.8, 6.2), (0.3, 1.0), (8.1, 1.1, 12.8, 6.9))
    upright(c, g, (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0), name=r"E_\mathrm{k}")
    level_axis(c, g, range(1, 5))
    c.segment(g(0.8, 0.5), g(6.2, 0.5), color=GREY, width=0.9, dash="dashed")
    line(c, g, EK, 0.8, 6.2, KINETIC, 1.6, n=200)
    for r, v in SLOPES.items():
        c.point(g(r, v), color=KINETIC, r=2.8, hollow=True)
    text(c, *g(6.15, 0.5), "free atom", GREY, "above left", gap=3)
    text(c, *g(2.6, 0.77), "points: from slopes", pos="right", gap=0)
    text(c, *g(2.6, 0.73), "line: exact", KINETIC, "right", gap=0)
