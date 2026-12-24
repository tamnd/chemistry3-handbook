"""O2, Chapter 14, fig:ser-wall. The last step in the wall of a bacterium, without and with penicillin."""

from _o2_14 import CENTRE, IN, OUT, WALL, cross, floor, general, goes, lines, mark, math, page, panel, penicillin, serine, tint, words

from chb.figlib import FULL, figure

H = 3.5


def net(c, x0, x1, y, gaps):
    """Four threads of sugars between x0 and x1, and the links between them. gaps names the links (row, place) that are missing."""
    high, n = 0.95, 5
    for j in range(4):
        yy = y + j * high
        c.path([(x0 - 0.2, yy), (x1 + 0.2, yy)], color=WALL, width=1.0)
        m = 9
        for i in range(m):
            x = x0 + (x1 - x0) * i / (m - 1)
            c.polygon([(x + 0.15 * math.cos(math.radians(60 * k)), yy + 0.15 * math.sin(math.radians(60 * k))) for k in range(6)], fill=tint(WALL, 0.65), color=WALL, width=0.8)
        if j == 3:
            continue
        for i in range(n):
            x = x0 + (x1 - x0) * (2 * i + (j % 2)) / (m - 1)
            if x > x1 + 0.01:
                continue
            if (j, i) in gaps:
                c.path([(x, yy + 0.15), (x, yy + 0.36)], color=NOTE_INK, width=1.6)
                c.path([(x, yy + high - 0.36), (x, yy + high - 0.15)], color=NOTE_INK, width=1.6)
            else:
                c.path([(x, yy + 0.15), (x, yy + high - 0.15)], color=NOTE_INK, width=1.6)


NOTE_INK = "#A16207"


@figure("o2-14-wall-that-stays-open", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows. Above left, a green net: four threads of sugars with a brown link at each crossing. Above right, an acyl group on the serine of a violet enzyme, and the amine of a "
            "neighbour thread comes in, so that a new link is made. Below left, the same net with many broken links. Below right, the opened penicillin on the serine, with its amine half "
            "still tied to it, and the amine of the neighbour thread is stopped by a cross.")
def wall(c):
    page(c, FULL, H)
    for y0, gaps, broken in ((4.5, (), False), (0.08, ((0, 1), (0, 3), (1, 0), (1, 2), (2, 1), (2, 2), (2, 4)), True)):
        panel(c, 0.08, y0, 13.38, y0 + 4.3, "muted", 0.985)
        net(c, 0.6, 4.4, y0 + 0.9, gaps)
        words(c, 2.5, y0 + 0.4, "links missing" if broken else "links tied", OUT if broken else "ink")
        floor(c, 5.5, 9.6, y0 + 0.95, 0.75, name="enzyme of the wall")
        if broken:
            _, at = penicillin(c, 7.2, y0 + 2.45, 0.6, opened="serine")
            mark(c, at(4), CENTRE, k=0.6, r=0.22)
            q = at(21)
            c.path([q, (q[0], y0 + 0.95)], color="ink", width=1.1)
            words(c, 9.75, y0 + 0.4, "nobody has left", OUT, "right")
        else:
            _, at = serine(c, 7.2, y0 + 1.95, 0.72, acyl="")
            c.path([at(7), (at(7)[0], y0 + 0.95)], color="ink", width=1.1)
            q = at(1)
            c.path([q, q + (-0.35, 0.0)], color="ink", width=1.1)
            c.rounded_rect(q[0] - 1.55, q[1] - 0.24, q[0] - 0.35, q[1] + 0.24, 0.12, fill=tint(NOTE_INK, 0.75), color=NOTE_INK, width=0.9)
            words(c, q[0] - 0.95, q[1], "peptide")
            mark(c, at(2), CENTRE, k=0.6, r=0.24)
            words(c, 9.75, y0 + 0.4, "a new link", IN, "right")
        # the amine of the neighbour thread
        y = y0 + 3.3
        general(c, "[NH2:1][CH3:2]", {1: (0, 0), 2: (1, 0)}, 11.05, y, names={2: ""}, colours={1: IN}, bond=0.72, anchor=1, h={1: "left"})
        c.rounded_rect(11.77, y - 0.24, 12.97, y + 0.24, 0.12, fill=tint(NOTE_INK, 0.75), color=NOTE_INK, width=0.9)
        words(c, 12.37, y, "peptide")
        lines(c, 12.27, y - 0.8, ["neighbour", "thread"], WALL)
        if broken:
            goes(c, (10.7, y - 0.28), (10.2, y - 0.55), IN, 1.2, "dashed")
            cross(c, 9.92, y - 0.7, 0.18)
        else:
            goes(c, (10.4, y - 0.15), at(2) + (0.45, -0.1), IN, 1.3)
