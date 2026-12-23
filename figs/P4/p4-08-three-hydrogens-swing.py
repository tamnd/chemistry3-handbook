"""P4, Chapter 8, fig:pas-three-hydrogens-swing. The still picture of interactive/three-hydrogens-swing: the motions at the pass."""

from _p4_08 import FULL, INK, PASS, SMALL, WAY, ball, bond, page, text

from chb.figlib import figure

H = 2.35
ROWS = ((4.9, "the outer atoms out and in", "2054 per cm", INK, ((-0.75, 0), (0, 0), (0.75, 0))),
        (3.0, "the row bends (two of these)", "892 per cm", INK, ((0, 0.5), (0, -0.75), (0, 0.5))),
        (1.1, "the middle atom changes sides", "no way back: 1499i", PASS, ((-0.35, 0), (0.62, 0), (-0.35, 0))))


@figure("p4-08-three-hydrogens-swing", size=(FULL, H), kind="particles",
        alt="Three rows of three hydrogen atoms with arrows. First, the outer atoms move away from the middle one. Second, the outer atoms move up and the middle one down. Third, the middle atom moves "
            "to the right and the outer ones a little to the left.")
def swing(c):
    page(c, FULL, H)
    for y, name, number, k, ways in ROWS:
        xs = (1.4, 3.3, 5.2)
        bond(c, xs[0], xs[2], y, "muted", "dashed" if k == PASS else "solid", 1.8)
        for x, (u, v) in zip(xs, ways, strict=True):
            ball(c, x, y, 0.3)
            if u or v:
                n = (u * u + v * v) ** 0.5
                p = (x + 0.36 * u / n, y + 0.36 * v / n)
                c.arrow(p, (p[0] + u, p[1] + v), color=WAY, width=1.8)
        c.text((6.9, y + 0.24), name, pos="right", gap=0, color=k)
        c.text((6.9, y - 0.28), number, pos="right", gap=0, size=SMALL, color=k)
