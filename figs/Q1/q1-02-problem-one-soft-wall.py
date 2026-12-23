"""Q1, Chapter 2, fig:box-problem-one-soft-wall. A well of 0.5 nm, hard at the left and 5 eV high at the right."""

from _q1_02 import INK, POTENTIAL, WALL, block, frame, page, text, upright

from chb.figlib import figure

W, H = 3.7, 2.5


@figure("q1-02-problem-one-soft-wall", size=(W, H), kind="graph",
        alt="An energy axis with a well half a nanometre wide. Its left wall goes up without an end, and its right wall ends at 5 electronvolts and goes on to the right.")
def one(c):
    page(c, W, H)
    f = frame(c, (-0.12, 1.0), (0, 6.2), (1.1, 0.95, 8.9, 5.5))
    upright(c, f, (0, 1, 2, 3, 4, 5, 6), grid=False)
    block(c, f(-0.09, 0)[0], f(0, 0)[1], f(0, 0)[0], f(0, 6.2)[1])
    block(c, f(0.5, 0)[0], f(0, 0)[1], f(1, 0)[0], f(0, 5)[1])
    c.path([f(0, 6.2), f(0, 0), f(0.5, 0), f(0.5, 5), f(1, 5)], color=POTENTIAL, width=1.8)
    for s in (-1, 1):
        c.arrow(f(0.25 + 0.1 * s, 0) - (0, 0.4), f(0.25 + 0.25 * s, 0) - (0, 0.4), color=WALL, width=0.8)
    text(c, *f(0.25, 0) - (0, 0.4), "0.5 nm", INK)
    text(c, *f(0.75, 5), "5 eV", INK, "above", gap=4)
