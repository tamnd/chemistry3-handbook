"""Q1, Chapter 10, fig:ion-check-exact. Three curves for the question: exact, two unchanged functions, and one with a mistake."""

from _q1_10 import FULL, GREY, INK, ION, KINETIC, PLUS, TOTAL, curve, exact, figure, frame, level_axis, line, math, page, text, upright

H = 3.0
E = curve()


def wrong(r):
    """An invented curve: its valley is narrow and too deep on one side, and its right end is not the free atom."""
    a = 1 - math.exp(-1.15 * (r - 2.15))
    return -0.62 + 0.165 * a * a


assert abs(wrong(9) + 0.455) < 1e-3 and wrong(2.15) < exact(2.15)[0] and all(ION.two(r)[0] > exact(r)[0] for r in (1.0, 2.0, 4.0, 8.0))


@figure("q1-10-check-exact", size=(FULL, H), kind="graph",
        alt="Three energy curves against distance, marked a, b and c. Curve a has its lowest place at minus 0.60 and ends on the right at a dashed line at minus 0.5. Curve b lies above a everywhere and ends at the same line. Curve c goes a little lower than a near 2 bohr and ends on the right above the dashed line, near minus 0.455.")
def three(c):
    page(c, FULL, H)
    f = frame(c, (1, 9), (-0.64, -0.4), (1.6, 0.95, 12.6, 6.7))
    upright(c, f, (-0.6, -0.55, -0.5, -0.45, -0.4), name="E", digits=2)
    level_axis(c, f, range(1, 9))
    c.segment(f(1, -0.5), f(9, -0.5), color=GREY, width=0.9, dash="dashed")
    text(c, *f(1.55, -0.5), "atom and far proton", GREY, "above right", gap=22)
    line(c, f, E, 1, 9, TOTAL, 1.8, n=300)
    line(c, f, lambda r: ION.two(r)[0], 1, 9, PLUS, 1.8, n=300)
    line(c, f, wrong, 1, 9, KINETIC, 1.8, n=300)
    text(c, *f(4.4, E(4.4)), "(a)", TOTAL, "below right", gap=4, size="small")
    text(c, *f(2.38, ION.two(2.38)[0]), "(b)", PLUS, "above", gap=4, size="small")
    text(c, *f(6.5, wrong(6.5)), "(c)", KINETIC, "above", gap=4, size="small")
    assert INK
