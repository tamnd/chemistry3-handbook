"""S14, Chapter 11, fig:gia-one-molecule. A molecule leaves its crystal, and an atom leaves its net."""

from _s14_11 import CARBON, LINE, LONE, MOLECULAR, STRUT, page, step

from chb.figlib import FULL, figure

A = 1.1


def two(c, p, turn, colour=MOLECULAR):
    a, b = step(p, turn, 0.27), step(p, turn + 180, 0.27)
    c.segment(a, b, color=LINE, width=2.4)
    for q in (a, b):
        c.circle(q, 0.2, n=36, fill=colour, color="white", width=0.6)


@figure("s14-11-one-molecule-you-can-hold", size=(FULL, 2.35), kind="particles",
        alt="Left: a crystal of small molecules of two atoms each. One molecule stands outside with an arrow, its place is empty, and no line is cut. "
            "Right: a net in which each atom has four lines. One atom stands outside with an arrow, and four cut lines end round its empty place.")
def one_molecule(c):
    page(c, FULL, 2.35)
    for i in range(4):
        for j in range(4):
            p, turn = (0.75 + 1.1 * i, 1.15 + 1.1 * j), 35 if (i + j) % 2 else 125
            if (i, j) == (3, 2):
                c.arrow(p, (5.05, p[1]), color=LONE, width=1.4)
                two(c, (5.6, p[1]), turn)
            else:
                two(c, p, turn)
    x0, y0, hole = 8.2, 1.15, (2, 2)

    def at(i, j):
        return x0 + A * i, y0 + A * j

    for i in range(4):
        for j in range(4):
            if (i, j) == hole:
                continue
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                cut = (i + di, j + dj) == hole
                k = 0.4 if cut else 0.52
                e = at(i + k * di, j + k * dj)
                c.segment(at(i, j), e, color=LONE if cut else LINE, width=2.4)
                if cut:
                    c.segment((e[0] - 0.13 * dj, e[1] - 0.13 * di), (e[0] + 0.13 * dj, e[1] + 0.13 * di), color=LONE, width=1.6)
    for i in range(4):
        for j in range(4):
            if (i, j) != hole:
                c.circle(at(i, j), 0.2, n=36, fill=CARBON, color="white", width=0.6)
    c.segment(at(2, 2), at(2.95, 3.8), color="white", width=4.0)
    c.arrow(at(2, 2), at(2.95, 3.8), color=LONE, width=1.4)
    c.circle(at(3.08, 4.05), 0.2, n=36, fill=CARBON, color="white", width=0.6)
    c.text((2.9, 0.3), STRUT + "no bond is cut")
    c.text((9.85, 0.3), STRUT + "each cut line costs a bond")
