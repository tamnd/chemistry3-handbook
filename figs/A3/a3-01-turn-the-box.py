"""A3, Chapter 1, fig:ins-turn. The parts of a small spectrometer in space. The figure of the page turns: interactive/turn-the-box.

The places are the same as in the program of the page: x to the right, y up, z to the reader, in centimetres of a model."""

import math

from _a3 import STRUT, page
from _a3_01 import BODY
from chb.figlib import FULL, figure

COLOURS = "real"
TURN, TILT, SCALE, MIDDLE = 20, 30, 0.72, (6.65, 3.75)
LAMP, SLIT1, GRATING, SLIT2, CUP, SEER = (-6, 0, 2.4), (-2.5, 0, 0.25), (1.0, 0, -1.9), (2.3, 0, 0.7), (3.3, 0, 2.7), (4.3, 0, 4.7)


def at(p):
    """The place on the page of a point in space, seen from the front, turned about the upright axis and tilted to the reader."""
    a, b = math.radians(TURN), math.radians(TILT)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), -p[0] * math.sin(a) + p[2] * math.cos(a)
    return MIDDLE[0] + SCALE * x, MIDDLE[1] + SCALE * (p[1] * math.cos(b) - z * math.sin(b))


def plate(c, p, u, w, h, fill, hole=0.0):
    """An upright plate with its middle at p, along the level direction u; a slit of the width hole cuts it in two."""
    n = math.hypot(*u)
    u = (u[0] / n, u[1] / n)
    for a, b in (((-w, -hole), (hole, w)) if hole else ((-w, w),)):
        c.polygon([at((p[0] + s * u[0], p[1] + t, p[2] + s * u[1])) for s, t in ((a, -h), (b, -h), (b, h), (a, h))], fill=fill, color=BODY, width=1.0)


def cube(c, p, r, h, fill, edge):
    """An upright box, drawn as its upper face and the two faces that look to the reader."""
    q = [(p[0] + r * i, p[2] + r * j) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    top, foot = [at((x, p[1] + h, z)) for x, z in q], [at((x, p[1] - h, z)) for x, z in q]
    for i, j in ((3, 2), (2, 1), (0, 3)):
        if (top[j][0] - top[i][0]) > 0:
            c.polygon([foot[i], foot[j], top[j], top[i]], fill=fill, color=edge, width=1.0, opacity=0.75)
    c.polygon(top, fill=fill, color=edge, width=1.0, opacity=0.9)


@figure("a3-01-turn-the-box", size=(FULL, 2.5), kind="apparatus",
        alt="The parts of a spectrometer in space on a flat plate: a lamp at the left, a wall with a slit, a grating at the back, a second wall with a slit, a "
            "cup and a detector in front. White light goes from the lamp to the grating, and green light from there through the cup to the detector.")
def space(c):
    page(c, FULL, 2.5)
    c.polygon([at((x, -1.1, z)) for x, z in ((-7.0, -2.9), (6.0, -2.9), (6.0, 5.7), (-7.0, 5.7))], fill="#F3F4F6", color="#9CA3AF", width=0.8)
    d = (GRATING[0] - LAMP[0], GRATING[2] - LAMP[2])
    e = (SEER[0] - GRATING[0], SEER[2] - GRATING[2])
    plate(c, GRATING, (1.0, 0.12), 1.0, 0.9, "#D1D5DB")
    for k in range(-8, 9):
        c.segment(at((GRATING[0] + 0.115 * k, -0.9, GRATING[2] + 0.0138 * k)), at((GRATING[0] + 0.115 * k, 0.9, GRATING[2] + 0.0138 * k)), color=BODY, width=0.4)
    c.segment(at(SLIT1), at(GRATING), color="#E0B93A", width=3.0)
    plate(c, SLIT1, (-d[1], d[0]), 0.9, 0.9, "#9CA3AF", 0.12)
    c.segment(at(LAMP), at(SLIT1), color="#E0B93A", width=3.0)
    c.circle(at(LAMP), 0.4, fill="#FDE68A", color="#A16207", width=1.3)
    c.segment(at(GRATING), at(SLIT2), color="#16A34A", width=3.0)
    plate(c, SLIT2, (-e[1], e[0]), 0.9, 0.9, "#9CA3AF", 0.12)
    c.segment(at(SLIT2), at(CUP), color="#16A34A", width=3.0)
    cube(c, CUP, 0.42, 0.85, "#BFDDF7", "#5B6472")
    c.segment(at((CUP[0] + 0.2, 0, CUP[2] + 0.42)), at(SEER), color="#16A34A", width=3.0)
    cube(c, SEER, 0.42, 0.5, "#6FA8A8", "#0F6868")
    for p, w, dx, dy in ((LAMP, "lamp", 0, -0.75), (SLIT1, "slit", 0, 1.05), (GRATING, "grating", 0, 0.95), (SLIT2, "slit", 0.3, 0.95), (CUP, "cup", 0.3, 0.95),
                         (SEER, "detector", 0.3, -0.85)):
        q = at(p)
        c.text((q[0] + dx, q[1] + dy), STRUT + w)
