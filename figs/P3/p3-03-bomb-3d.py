"""P3, Chapter 3, fig:tab-bomb, the still picture of interactive/p3-bomb. The calorimeter cut through its middle: the back half in space."""

import math

from _p3_03 import HEAT, MATTER, STEEL, STOCK, grey, note, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
TURN, TILT = -32, 22                                     # degrees
RB, BT, HB, HW = 1.7, 0.08, 3.3, 3.0                     # the bucket: radius, wall, height, and the height of the water
RV, RI, V0, I0, I1, V1 = 0.85, 0.62, 0.22, 0.46, 2.12, 2.42   # the vessel: outer and inner radius, foot, floor, lid from I1 to V1
RL = 0.96
WATER = "#BFD9F2"


def view(x, y, z, turn=TURN, tilt=TILT):
    """A point of space on the page, with the turn about the upright axis and then the tilt."""
    a, b = math.radians(turn), math.radians(tilt)
    d = z * math.cos(a) - x * math.sin(a)
    return x * math.cos(a) + z * math.sin(a), y * math.cos(b) - d * math.sin(b)


def shell(r, y0, y1, inside, turn=TURN, n=30):
    """The facets of the back half of a tube that the eye sees, each with its brightness from 0 to 1."""
    out = []
    for k in range(n):
        t0, t1 = math.pi * k / n, math.pi * (k + 1) / n
        s = math.sin((t0 + t1) / 2 + math.radians(turn))
        if (s > 0) == inside:
            p = [(r * math.cos(t), y, -r * math.sin(t)) for t, y in ((t0, y0), (t1, y0), (t1, y1), (t0, y1))]
            out.append((p, abs(s)))
    return out


def disc(r, y, n=40):
    return [(r * math.cos(math.pi * k / n), y, -r * math.sin(math.pi * k / n)) for k in range(n + 1)]


@figure("p3-03-bomb-3d", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="The calorimeter cut open through its middle and seen from the side and a little from above. A bucket of water holds a thick steel vessel with a lid. "
            "Inside the vessel is oxygen, and a cup with the sample under two wires. A stirrer and a thermometer stand in the water.")
def bomb(c):
    page(c, FULL, 3.3)
    s, ox, oy = 1.62, 6.6, 1.15
    at = lambda x, y, z=0.0: (ox + s * view(x, y, z)[0], oy + s * view(x, y, z)[1])
    face = lambda pts, col, line=None, w=0.7: c.path([at(*p) for p in pts], closed=True, fill=col, color=line, width=w)
    flat = lambda x0, y0, x1, y1, col, line=None: face([(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], col, line)
    ri = RB - BT
    for p, b in shell(ri, 0, HB, True):
        face(p, tint(STOCK, 0.62 + 0.25 * b))
    face(disc(ri, HW), tint("#7DB2E3", 0.35), "#5B8FC2")
    for p, b in shell(RI, I0, I1, True):
        face(p, tint(STEEL, 0.15 + 0.6 * b))
    face(disc(RI, I0), tint(STEEL, 0.25))
    for p, b in shell(RB, 0, HB, False):
        face(p, tint(STOCK, 0.35 + 0.4 * b))
    # the cut
    for x0, y0, x1, y1 in ((-ri, BT, -RV, HW), (RV, BT, ri, HW), (-RV, BT, RV, V0), (-RL, V1, RL, HW), (-RL, V0, RL, V0)):
        flat(x0, y0, x1, y1, WATER)
    for x in (-RL, RV):
        flat(x, I1, x + RL - RV, V1, STEEL)
    for x0, y0, x1, y1 in ((-RV, V0, RV, I0), (-RV, I0, -RI, I1), (RI, I0, RV, I1)):
        flat(x0, y0, x1, y1, STEEL)
    flat(-RL, I1, RL, V1, tint(STOCK, 0.45))
    for x0, y0, x1, y1 in ((-RB, 0, RB, BT), (-RB, 0, -ri, HB), (ri, 0, RB, HB)):
        flat(x0, y0, x1, y1, tint(STOCK, 0.2))
    flat(0.5, V1, 0.74, V1 + 0.3, tint(STOCK, 0.6), "ink")
    c.path([at(*p) for p in ((-RV, V0), (-RV, I1), (-RL, I1), (-RL, V1), (RL, V1), (RL, I1), (RV, I1), (RV, V0))], closed=True, color="ink", width=1.0)
    c.path([at(*p) for p in ((-RI, I0), (RI, I0), (RI, I1), (-RI, I1))], closed=True, color="ink", width=0.8)
    c.path([at(*p) for p in disc(RB, HB)], color="ink", width=0.9)
    c.path([at(*p) for p in ((-RB, HB), (-RB, 0), (RB, 0), (RB, HB))], color="ink", width=1.0)
    # what stands in the plane of the cut
    for x in (-0.18, 0.18):
        c.segment(at(x, 1.05), at(x, 3.95), color=MATTER, width=1.5)
    c.path([at(-0.18, 1.05), at(-0.05, 0.86), at(0.05, 0.86), at(0.18, 1.05)], color=MATTER, width=1.0)
    c.path([at(-0.28, 0.9), at(-0.2, 0.66), at(0.2, 0.66), at(0.28, 0.9)], color="ink", width=1.6)
    c.path([at(-0.16, 0.68), at(0.16, 0.68), at(0.16, 0.84), at(-0.16, 0.84)], closed=True, fill="white", color="ink", width=0.7)
    c.segment(at(-1.28, 0.55), at(-1.28, 4.0), color="ink", width=1.8)
    for q in (0.55, 1.7):
        c.segment(at(-1.5, q - 0.06), at(-1.06, q + 0.06), color="ink", width=2.6)
    c.segment(at(1.25, 0.7), at(1.25, 4.1), color="ink", width=4.2)
    c.segment(at(1.25, 0.7), at(1.25, 4.05), color="white", width=3.0)
    c.segment(at(1.25, 0.7), at(1.25, 2.9), color=HEAT, width=2.0)
    c.circle(at(1.25, 0.65), 0.13, n=30, fill=HEAT, color="ink", width=0.7)
    for p, q, t, pos in ((at(1.25, 3.6), (10.2, 7.5), "thermometer", "right"), (at(0.62, 2.58), (10.4, 5.9), "valve in the steel lid", "right"),
                         (at(1.05, 1.9), (10.4, 5.05), "water", "right"), (at(0.42, 1.5), (10.4, 4.1), "oxygen, pressed in", "right"),
                         (at(0.12, 0.76), (10.4, 3.0), "the sample in a cup", "right"), (at(-1.28, 3.7), (3.3, 6.3), "stirrer", "left"),
                         (at(-0.18, 3.75), (4.3, 7.7), "wires of the fuse", "left"), (at(-0.74, 1.3), (2.8, 2.6), "thick wall of steel", "left"),
                         (at(-1.66, 0.7), (2.8, 1.5), "bucket", "left")):
        note(c, p, q, t, pos)
    grey(c, 6.7, 0.3, "the front half is taken away")
