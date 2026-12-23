"""Q1, Chapter 12, fig:huc-error-any-ring. Square, hexagon, ring of eight, and the ion of cyclopentadiene."""

from _q1_12 import FULL, GAIN, KINETIC, chain, cloud, corners, lines, page, radius, ring, sticks

from chb.figlib import figure

FOUR = ((4, "", 4), (6, "", 6), (8, "", 8), (5, "{-}", 6))


@figure("q1-12-error-any-ring-is-aromatic", size=(FULL, 2.35), kind="structure",
        alt="Four rings. A square with two double bonds and four electrons, a hexagon with three double bonds and six electrons, a ring of eight with four double bonds and eight electrons, and a "
            "ring of five with two double bonds, two dots at the last corner, a minus and six electrons. The hexagon and the ring of five are marked as aromatic, the other two as not.")
def rings(c):
    page(c, FULL, 2.35)
    for i, (n, sign, e) in enumerate(FOUR):
        at = (1.75 + 3.3 * i, 3.95)
        p = corners(n, 0.98 * radius(n), at, 90 if n in (5, 6) else 90 + 180 / n)
        doubles = [(1, 2), (3, 4)] if n == 5 else [(k, k + 1) for k in range(0, n, 2)]
        sticks(c, p, ring(n), doubles, width=1.7, gap=0.15)
        if n == 5:
            for d in (-0.1, 0.1):
                c.circle((p[0][0] + d, p[0][1] + 0.17), 0.05, color=None, fill="ink")
            c.label((p[0][0] + 0.25, p[0][1] + 0.25), sign, pos="right", gap=0)
        good = e % 4 == 2
        assert (cloud(n, ring(n), e)[3] - (cloud(n, chain(n), e)[3]) > 0.5) == good
        lines(c, at[0], 1.75, f"{ {4: 'four', 6: 'six', 8: 'eight'}[e]} electrons")
        lines(c, at[0], 1.15, "aromatic" if good else "not aromatic", color=GAIN if good else KINETIC)
