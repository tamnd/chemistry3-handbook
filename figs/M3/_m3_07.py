"""The numbers of M3 Chapter 7 and the things that several of its figures draw: charges, plates, a weight on springs, a finger, a phone.

    shift(3000)                       metres that the pull of the earth shifts a weight that rings at 3 kHz, here 27.6 nm
    farad(1e-4, 1e-4, 2.25)           the capacitance of a flat pair of plates, here 20 pF
    through(3)                        pF of a fingertip through three sheets of paper and the glass of the example, here 1.41

Sources: permittivities, d33 and the crystal record 2100858 as the text cites them; the sizes of the examples are ours. A plus charge is red and
a minus charge is blue, and the sign always stands in the circle.
"""

import math

from _m3 import *
from chb.figlib import FULL, figure  # noqa: F401

W = 2.54 * FULL                                        # the width of the page in cm
EPS0, G = 8.854e-12, 9.81
PLUS, MINUS, SOLID, GLASS = "#B91C1C", "#1D4ED8", "#B45309", "#0F766E"
SKIN, SKINLINE = "#EBC3A0", "#8A5A33"


def shift(f0):
    return G / (2 * math.pi * f0) ** 2


def farad(area, d, eps=1.0):
    return EPS0 * eps * area / d


def through(n, sheet=0.1, eps=1.4, glass=0.10, area=50e-6):
    """pF of a finger on n sheets of paper on a glass that counts as glass mm of empty space."""
    return farad(area, (glass + n * sheet / eps) * 1e-3) * 1e12


assert round(shift(3000) * 1e9, 1) == 27.6 and round(farad(1e-4, 1e-4, 2.25) * 9e12) == 179
assert [round(through(n), 2) for n in (0, 1, 2, 3, 5, 10)] == [4.43, 2.58, 1.82, 1.41, 0.97, 0.54]


def charge(c, x, y, sign, r=0.15, layer=MARK):
    """A charge in a circle: +1 or -1."""
    col = PLUS if sign > 0 else MINUS
    c.circle((x, y), r, fill=tint(col, 0.75), color=col, width=0.9, layer=layer)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=col, width=1.1, layer=layer)
    if sign > 0:
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=col, width=1.1, layer=layer)


def plate(c, x0, x1, y, thick=0.18, colour=METAL):
    rect(c, x0, y - thick / 2, x1, y + thick / 2, colour=colour, width=0.8, fill=tint(colour, 0.45), layer=FILL)


def slab(c, x0, y0, x1, y1, colour=SOLID, share=0.82, width=1.0):
    rect(c, x0, y0, x1, y1, colour=colour, width=width, fill=tint(colour, share), layer=FILL)


def coil(c, x0, y0, x1, y1, turns=5, wide=0.13, colour=LINE, width=1.1):
    """A spring between two points."""
    dx, dy = x1 - x0, y1 - y0
    long_ = math.hypot(dx, dy)
    ux, uy = dx / long_, dy / long_
    pts = [(x0, y0)]
    for k in range(2 * turns):
        s = (0.12 + 0.76 * (k + 0.5) / (2 * turns)) * long_
        t = wide if k % 2 else -wide
        pts.append((x0 + ux * s - uy * t, y0 + uy * s + ux * t))
    c.path([*pts, (x1, y1)], color=colour, width=width)


def turned(pts, x, y, angle):
    """Points turned by the angle in degrees round (0, 0) and moved to (x, y)."""
    a = math.radians(angle)
    return [(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in pts]


def poly(c, pts, x, y, angle, colour, fill, width=1.0, layer=FILL):
    c.path(turned(pts, x, y, angle), closed=True, color=colour, width=width, fill=fill, layer=layer)


def box(w, h):
    return [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]


def sensor(c, x, y, out, angle=0, size=1.0, plates=True, gap=0.55):
    """A weight between two plates on two springs, in a frame. out is the shift towards the lower plate, from -1 to 1 of the gap."""
    s = size
    w, h, tall, room = 1.35 * s, 0.62 * s, 0.14 * s, gap * s
    ymid = -out * room
    top = h / 2 + room + tall / 2
    if plates:
        for sg in (1, -1):
            poly(c, [(u, v + sg * top) for u, v in box(1.7 * s, tall)], x, y, angle, LINE, tint(METAL, 0.45), 0.8)
    for sg in (1, -1):
        wall = turned([(sg * 1.55 * s, 0)], x, y, angle)[0]
        end = turned([(sg * w / 2, ymid)], x, y, angle)[0]
        coil(c, *end, *wall, turns=4, wide=0.1 * s)
        a, b = turned([(sg * 1.55 * s, -0.35 * s), (sg * 1.55 * s, 0.35 * s)], x, y, angle)
        c.segment(a, b, color=LINE, width=2.4)
    poly(c, [(u, v + ymid) for u, v in box(w, h)], x, y, angle, LINE, tint(PULL, 0.7), 1.1, MARK)


def phone(c, x, y, h, angle=0, w=None):
    """A phone seen from the front, h cm long, with its middle at (x, y)."""
    w = w or 0.5 * h
    r = 0.09 * h

    def round_(w, h, r):
        out = []
        for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
            out += [(cx + r * math.cos(math.radians(a0 + 15 * k)), cy + r * math.sin(math.radians(a0 + 15 * k))) for k in range(7)]
        return out
    poly(c, round_(w, h, r), x, y, angle, LINE, "#374151", 1.0)
    poly(c, round_(w - 0.08 * h, h - 0.08 * h, 0.7 * r), x, y, angle, LINE, "#F8FAFC", 0.6)


def finger(c, x, y, wide=0.9, tall=1.7, lean=0.0, fill=SKIN, line_=SKINLINE, layer=FILL):
    """A finger from above with its tip at (x, y). lean moves its upper end to the right."""
    r = 0.45 * wide
    tip = [(x + wide / 2 * math.cos(math.radians(180 + 15 * k)), y + r * (1 + math.sin(math.radians(180 + 15 * k)))) for k in range(13)]
    c.path([*tip, (x + lean + wide / 2, y + tall), (x + lean - wide / 2, y + tall)], closed=True, color=line_, width=1.0, fill=fill, layer=layer)
