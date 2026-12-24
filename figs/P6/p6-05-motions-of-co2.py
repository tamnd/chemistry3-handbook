"""P6, Chapter 5, fig:stp-co2-motions. The four ways in which carbon dioxide shakes."""

from _p6_05 import BEND, ENERGY, FAST, FULL, GREY, MANY, SLOW, SMALL, WAY, arrow, elements, page, words

from chb.figlib import figure


def line(c, x, y, moves, color):
    """Three atoms on a line about (x, y), each with an arrow, or with a cross or a dot in a ring for the way through the page."""
    c.segment((x - 1.25, y + 0.05), (x + 1.25, y + 0.05), width=1.3)
    c.segment((x - 1.25, y - 0.05), (x + 1.25, y - 0.05), width=1.3)
    for s, dx, r, m in (("O", -1.25, 0.3, moves[0]), ("C", 0, 0.3, moves[1]), ("O", 1.25, 0.3, moves[2])):
        p = (x + dx, y)
        elements.atom(c, p, s, r=r)
        if isinstance(m, str):
            q = (p[0], y - 0.62)
            c.circle(q, 0.15, color=color, width=1.2, fill="white")
            if m == "to you":
                c.circle(q, 0.045, color=color, fill=color, width=0.8)
            else:
                for u in (-1, 1):
                    c.segment((q[0] - 0.1, q[1] - 0.1 * u), (q[0] + 0.1, q[1] + 0.1 * u), color=color, width=1.1)
        else:
            u, v = m
            n = max(abs(u), abs(v))
            if v == 0:                                       # both arrows of a bond would lie on it, so they stand over the atoms
                arrow(c, (p[0] - 0.7 * u, y + 0.52), (p[0] + 0.7 * u, y + 0.52), color=color, width=1.5)
                continue
            arrow(c, (p[0] + 0.32 * u / n, y + 0.32 * v / n), (p[0] + (0.32 / n + 1) * u, y + (0.32 / n + 1) * v), color=color, width=1.5)


@figure("p6-05-motions-of-co2", size=(FULL, 3.0), kind="structure",
        alt="Four drawings of a line of O, C and O. First the bend up and down: the oxygens go up and the carbon goes down. Then "
            "the bend to the front and the back. Both have 667. Then the slow stretch with 1333: both oxygens go out and the "
            "carbon rests. Then the fast stretch with 2349: the carbon goes right and both oxygens go left.")
def f(c):
    page(c, FULL, 3.0)
    for x, y, moves, name, w, th, color in (
            (3.3, 5.7, ((0, 0.42), (0, -0.55), (0, 0.42)), "the bend, up and down", 667, BEND, WAY),
            (10.1, 5.7, ("to you", "from you", "to you"), "the bend, front and back", 667, BEND, WAY),
            (3.3, 2.15, ((-0.5, 0), (0, 0), (0.5, 0)), "the slow stretch", 1333, SLOW, MANY),
            (10.1, 2.15, ((-0.3, 0), (0.42, 0), (-0.3, 0)), "the fast stretch", 2349, FAST, ENERGY)):
        if moves[1] == (0, 0):
            c.segment((x - 1.25, y + 0.05), (x + 1.25, y + 0.05), width=1.3)
            c.segment((x - 1.25, y - 0.05), (x + 1.25, y - 0.05), width=1.3)
            elements.atom(c, (x, y), "C", r=0.3)
            for k in (-1, 1):
                elements.atom(c, (x + 1.25 * k, y), "O", r=0.3)
                arrow(c, (x + 1.57 * k, y), (x + 2.07 * k, y), color=color, width=1.5)
        else:
            line(c, x, y, moves, color)
        words(c, x, y + 1.3, name, color=color)
        words(c, x, y - 1.25, f"{w} cm" + r"$^{-1}$" + f", or {th:.0f} K", size=SMALL, color=GREY)
    c.segment((0.4, 3.75), (13.1, 3.75), color=GREY, width=0.4)
    c.segment((6.7, 0.4), (6.7, 7.4), color=GREY, width=0.4)
