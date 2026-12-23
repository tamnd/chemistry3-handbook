"""E1, Chapter 10, fig:glu-six-units. The units of six plastics."""

import math

from _e1_10 import OXYGEN, bond2, letter, page, polar, words

from chb.figlib import FULL, figure

GREEN = "#15803D"


def bracket(c, x0, x1, y, h=0.62):
    for x, s in ((x0, 1), (x1, -1)):
        c.path([(x + 0.13 * s, y - h), (x, y - h), (x, y + h), (x + 0.13 * s, y + h)], color="ink", width=1.3)
    c.label((x1 + 0.2, y - h + 0.02), "n", pos="center", tick=False)


def ring(c, p, r=0.46, start=90):
    pts = [polar(p, start + 60 * k, r) for k in range(6)]
    c.path(pts, closed=True, color="ink", width=1.3)
    for k in (0, 2, 4):
        a, b = pts[k], pts[(k + 1) % 6]
        f = 0.8
        c.segment(*[(p[0] + f * (u[0] - p[0]) + 0.1 * (p[0] + f * ((a[0] + b[0]) / 2 - p[0]) - u[0]) * 0, p[1] + f * (u[1] - p[1])) for u in (a, b)], color="ink", width=1.1)
    return pts


def vinyl(c, x, y, side):
    """The two carbons of a unit CH2-CHX in brackets, with the group X above the second one."""
    b = 0.62
    a = (x, y - 0.16)
    d = (a[0] + b * math.cos(math.radians(30)), a[1] + b * math.sin(math.radians(30)))
    c.path([(a[0] - 0.62, a[1] + 0.3), a, d, (d[0] + 0.62, d[1] - 0.3)], color="ink", width=1.4)
    bracket(c, a[0] - 0.34, d[0] + 0.34, y)
    if side == "Me":
        c.segment(d, (d[0], d[1] + 0.62), color="ink", width=1.4)
    elif side == "Cl":
        c.segment(d, (d[0], d[1] + 0.55), color="ink", width=1.4)
        letter(c, (d[0], d[1] + 0.72), r"\mathrm{Cl}", 0.2, GREEN)
    elif side == "Ph":
        c.segment(d, (d[0], d[1] + 0.66), color="ink", width=1.4)
        ring(c, (d[0], d[1] + 1.12))


def oxygen(c, p):
    letter(c, p, r"\mathrm{O}", 0.15, OXYGEN)


def up_o(c, p, s=1):
    """A double bond from the carbon p up or down to an oxygen."""
    q = (p[0], p[1] + 0.62 * s)
    for d in (-0.05, 0.05):
        c.segment((p[0] + d, p[1]), (q[0] + d, q[1]), color="ink", width=1.2)
    oxygen(c, (q[0], q[1] + 0.05 * s))


@figure("e1-10-six-units", size=(FULL, 3.5), kind="structure",
        alt="Six structures in brackets with the letter n. Polyethylene, 2 and 4: two carbons with no side group. Polypropylene, 5: one side group of one carbon. PVC, 3: a chlorine. Polystyrene, 6: a ring "
            "of six carbons. PLA, 7: an oxygen, a carbon with a side group of one carbon, and a carbon with a double bond to an oxygen. PET, 1: a ring between two carbons with double bonds to oxygen, then oxygen, two carbons and oxygen.")
def units(c):
    page(c, FULL, 3.5)
    y = 6.6
    for x, side, lines in ((1.1, "", ["polyethylene", "2 and 4"]), (4.45, "Me", ["polypropylene", "5"]), (7.8, "Cl", ["PVC", "3"]), (11.15, "Ph", ["polystyrene", "6"])):
        vinyl(c, x, y, side)
        words(c, x + 0.27, y - 1.35, lines)
    y, b = 2.35, 0.62
    dx, dy = b * math.cos(math.radians(30)), b * 0.5
    # PLA: O - CH(CH3) - C(=O)
    x = 1.0
    p = [(x + dx * k, y + (dy if k % 2 else 0) - 0.16) for k in range(-1, 4)]
    c.path(p, color="ink", width=1.4)
    c.segment(p[2], (p[2][0], p[2][1] - b), color="ink", width=1.4)
    up_o(c, p[3])
    oxygen(c, p[1])
    bracket(c, p[1][0] - 0.28, p[3][0] + 0.3, y, 1.0)
    words(c, x + 0.6, y - 1.75, ["PLA", "a 7"])
    # PET: C(=O) - ring - C(=O) - O - CH2 - CH2 - O
    x = 6.0
    p0 = (x - dx, y - 0.16)
    c1 = (x, y - 0.16 + dy)
    m = (x + 0.46 + 0.53 + 0.0, y - 0.16 + dy)
    c2 = (m[0] + 0.99, c1[1])
    c.segment(p0, c1, color="ink", width=1.4)
    up_o(c, c1)
    c.segment(c1, (m[0] - 0.46, c1[1]), color="ink", width=1.4)
    ring(c, m, 0.46, 0)
    c.segment((m[0] + 0.46, c1[1]), c2, color="ink", width=1.4)
    up_o(c, c2)
    tail = [(c2[0] + dx * k, c2[1] - (dy if k % 2 else 0)) for k in range(6)]
    c.path(tail, color="ink", width=1.4)
    oxygen(c, tail[1])
    oxygen(c, tail[4])
    bracket(c, x - 0.3, tail[4][0] + 0.27, y, 1.0)
    words(c, (x + tail[4][0]) / 2, y - 1.75, ["PET", "1"])
    assert bond2
