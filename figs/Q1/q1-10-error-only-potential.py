"""Q1, Chapter 10, fig:ion-error-potential. The curve that a store of energy would have, crossed out, and the exact curve."""

from _q1_10 import GREY, ION, KINETIC, NARROW, TOTAL, cross, curve, figure, frame, line, math, page, text

H = 2.8
E = curve()
DEEP = (exact := ION.exact(2.0))[0]
assert round((-0.5 - DEEP) * ION.HARTREE, 2) == 2.79


@figure("q1-10-error-only-potential", size=(NARROW, H), kind="graph",
        alt="Two small graphs of energy against distance with a dashed line for the separate parts. Left, crossed out: a curve whose valley lies above the line, so that breaking the bond would set energy free. Right: the exact curve, whose valley lies 2.79 electronvolts below the line, with an arrow up from the valley to the line.")
def store(c):
    page(c, NARROW, H)
    f = frame(c, (0.9, 7), (-0.13, 0.15), (0.6, 1.3, 5.8, 6.2))
    g = frame(c, (0.9, 7), (-0.13, 0.15), (7.0, 1.3, 12.3, 6.2))
    cross(c, 1.3, 1.8, 3.8, 5.5)
    for h in (f, g):
        c.path([h(0.9, -0.13), h(0.9, 0.15)], color=TOTAL, width=0.5, arrow="->")
        c.path([h(0.9, -0.13), h(7, -0.13)], color=TOTAL, width=0.5, arrow="->")
        c.segment(h(0.9, 0), h(7, 0), color=GREY, width=1.0, dash="dashed")
        text(c, *h(7, -0.13), "distance", pos="below left", gap=4)
        text(c, *h(0.9, 0.15), "energy", pos="right", gap=5)
    # an invented curve: a wall, a valley above the line, a hill, and the line at the right
    line(c, f, lambda r: 0.055 + 0.09 * math.exp(-1.6 * (r - 1.2)) - 0.055 * (r / 7) ** 3 + 0.05 * math.exp(-((r - 3.6) ** 2)), 1.3, 7, TOTAL, 1.9, n=200)
    text(c, *f(6.9, 0), "separate parts", GREY, "below left", gap=4)
    line(c, g, lambda r: E(r) + 0.5, 1.0, 7, TOTAL, 1.9, n=200)
    c.arrow(g(2, DEEP + 0.5), g(2, 0), color=KINETIC, width=1.3)
    text(c, *g(2.05, -0.018), "bring", KINETIC, "right", gap=3)
    text(c, *g(2.05, -0.042), "2.79 eV", KINETIC, "right", gap=3)
    text(c, *g(6.9, 0), "separate parts", GREY, "above left", gap=4)
    text(c, 3.2, 0.35, "a store", KINETIC, size="small")
    text(c, 9.65, 0.35, "the exact curve", size="small")
    assert exact
