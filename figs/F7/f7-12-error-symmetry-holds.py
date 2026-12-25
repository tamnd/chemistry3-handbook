"""F7, Chapter 12, fig:brk-error-holds. The idea that symmetry holds an octahedron, and the two curves that symmetry allows."""

from _f7_12 import MIRROR, TURN, WRONG, cross, hook, line, marble, page, paint, plot, six

from chb.figlib import FULL, figure


@figure("f7-12-error-symmetry-holds", size=(FULL, 2.6), kind="graph",
        alt="Left, with a cross: an octahedron, and arrows from all sides that press on it, with the words: symmetry holds it. Right, with a hook: an energy over a shift q. One curve has a valley in the middle and the other a top. Both are the same on the left and on the right side.")
def holds(c):
    page(c, FULL, 2.6)
    cross(c, (0.45, 6.05), 0.2)
    c.text((0.85, 6.05), "symmetry holds it", pos="right", gap=0, size="small")
    paint(six(c, (28, 20, 1.15, (2.7, 3.1)), rim=True))
    for x, y in ((0, 1), (0, -1), (1, 0.12), (-1, -0.12)):
        c.arrow((2.7 + 2.35 * x, 3.1 + 2.3 * y), (2.7 + 1.55 * x, 3.1 + 1.55 * y), color=WRONG, width=2.2)
    c.segment((5.6, 0.5), (5.6, 6.2), color="#CBD5E1", width=0.8)
    hook(c, (6.2, 6.05), 0.24)
    c.text((6.6, 6.05), "the same on both sides", pos="right", gap=0, size="small")
    p = plot(c, (6.6, 0.8), (12.7, 5.3), (-1.2, 1.2), (-1.35, 1.35), r"q", r"E")
    line(c, p, lambda q: 0.95 * q * q, -1.1, 1.1, color=TURN)
    line(c, p, lambda q: -0.95 * q * q, -1.1, 1.1, color=MIRROR, dash="dashed")
    marble(c, p(0, 0))
    c.text(p(0.66, 0.92), "a valley", size="small", color=TURN)
    c.text(p(0.66, -0.98), "a top", size="small", color=MIRROR)
