"""Q1, Chapter 10, fig:ion-curve-from-problems. Seven distances, seven problems, seven energies, and the curve through them."""

from _q1_10 import FULL, GREY, INK, ION, SQUARE, TOTAL, curve, exact, figure, frame, level_axis, line, lines, math, page, proton, text, tint, upright

H = 3.4
PLACES = (1.2, 1.5, 2.0, 2.7, 3.6, 4.8, 6.2)
E = curve()
LOW = {r["function"]: r for r in ION.table("lowest")}["exact"]
assert round(float(LOW["R_pm"]), 1) == 105.7


@figure("q1-10-curve-from-many-problems", size=(FULL, H), kind="graph",
        alt="A row of seven small pictures of the ion, each with a larger distance of its two protons. A thin line joins each picture with one point of a graph below. The points lie on a curve that falls steeply on the left, is lowest at 105.7 picometres, and rises slowly to minus 0.5 hartree on the right.")
def curve_from(c):
    page(c, FULL, H)
    f = frame(c, (0.6, 7.2), (-0.64, -0.44), (1.55, 1.15, 12.9, 5.5))
    upright(c, f, (-0.60, -0.55, -0.50, -0.45), name="E", digits=2, over=0.25)
    level_axis(c, f, range(1, 7))
    line(c, f, E, 0.8, 7.2, TOTAL, 1.5, n=160)
    c.segment(f(0.6, -0.5), f(7.2, -0.5), color=GREY, width=0.8, dash="dashed")
    text(c, *f(7.15, -0.5), "atom and far proton", GREY, "above left", gap=3, halo=True)
    k = 0.155
    for i, R in enumerate(PLACES):
        x, y = 3.05 + 1.58 * i, 7.55
        d = ION.cloud("exact", R)
        for p in lines(d, 0.006, (-6, 6, -3, 3), 90):
            c.path([(x + k * a, y + k * b) for a, b in p], closed=True, color=SQUARE, width=0.8, fill=tint(SQUARE, 0.82))
        for s in (-1, 1):
            proton(c, x + s * k * R / 2, y, 0.07)
        p = f(R, exact(R)[0])
        c.segment((x, y - 0.55), p, color=GREY, width=0.5)
        c.point(p, color=SQUARE, r=2.6)
    a, b = f(2.0, exact(2.0)[0])
    c.segment((a, b), f(2.0, -0.64), color=INK, width=0.6, dash="dashed")
    text(c, *f(2.0, -0.622), "105.7 pm", pos="right", gap=4)
    assert math.isclose(E(2.35), exact(2.35)[0], abs_tol=2e-4)
