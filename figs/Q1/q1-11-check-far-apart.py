"""Q1, Chapter 11, fig:pic-check-far. Three programs for one molecule, a sketch with invented numbers."""

from _q1_11 import FIRST, NARROW, SECOND, TOTAL, figure, frame, level_axis, line, math, page, text, upright, zero

H = 2.8


def curve(depth, end, r0=1.1, a=2.7):
    return lambda r: (depth + end) * ((1 - math.exp(-a * (r - r0))) ** 2 - 1) + end


@figure("q1-11-check-far-apart", size=(NARROW, H), kind="graph",
        alt="Three invented curves of energy against distance, with one valley near 1.1 angstrom each. a comes to the zero line of two free atoms from below. b has a valley too, crosses zero and ends far above it. c has the deepest valley and comes to zero as well.")
def programs(c):
    page(c, NARROW, H)
    f = frame(c, (0.75, 4), (-10.5, 14), (1.2, 1.1, 11.2, 6.2))
    upright(c, f, (-10, -5, 0, 5, 10), name="E")
    level_axis(c, f, (1, 2, 3), unit="\\text{\\AA}")
    zero(c, f)
    line(c, f, curve(6.5, 0), 0.75, 4, SECOND, 1.9, n=200)
    line(c, f, curve(5.0, 13), 0.75, 4, FIRST, 1.9, "dashed", 200)
    line(c, f, curve(9.6, 0), 0.75, 4, TOTAL, 1.9, "dash dot", 200)
    text(c, *f(1.62, -2.9), "(a)", SECOND, "above left", gap=2, size="small")
    text(c, *f(4, 13), "(b)", FIRST, "right", gap=4, size="small")
    text(c, *f(1.62, -5.3), "(c)", TOTAL, "right", gap=6, size="small")
    text(c, *f(3.2, 0), "two free atoms", "#4B5563", "below", gap=4)
