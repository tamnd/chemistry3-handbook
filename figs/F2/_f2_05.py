"""Shared by the figures of F2, Chapter 5: the glass of a solution, in centimetres of the real thing.

The vessels are those of `ch.glass`, so a level follows from a volume. The functions here add what the chapter needs besides: a liquid of any colour, a beaker that is tilted, a rod, a funnel, a dropper, a wash bottle and a stopper.
"""

import math

from _f2_04 import PUSH, SOLID, STEEL, WATER, display, grains, heap, scale, tint  # noqa: F401

from chb.figlib import chem as ch

PALE = tint(WATER, 0.86)          # water
DEEP = tint(WATER, 0.52)          # a solution, darker than it is, so that the eye can follow it
SALT = SOLID
GOOD = "#0F6868"                  # what is right


# ------------------------------------------------------------------------------------------- numbers of the chapter
def water_density(t):
    """The density of water with air in it, in g/mL, between 0 and 40 degrees (NIST GLP 10, equations 1 and 3)."""
    free = 999.97495 * (1 - (t - 3.983035) ** 2 * (t + 301.797) / (522528.9 * (t + 69.34881)))
    return (free + (-4.612 + 0.106 * t) / 1000) / 1000


assert abs(water_density(20) - 0.99820426) < 2e-8 and abs(water_density(10) - 0.99969915) < 2e-8


def rise(volume, width):
    """The height in mm of `volume` mL in a tube that is `width` cm wide."""
    return 10 * volume / (math.pi * width ** 2 / 4)


# --------------------------------------------------------------------------------------------------------- shapes
def below(points, z):
    """The part of a polygon that is not above the height z."""
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1], strict=True):
        if y0 <= z:
            out.append((x0, y0))
        if (y0 - z) * (y1 - z) < 0:
            t = (z - y0) / (y1 - y0)
            out.append((x0 + t * (x1 - x0), z))
    return out


def ring(outline, at, low=None, high=None):
    """The section of a vessel that turns round its axis, between two heights over its floor."""
    x, y = at
    pts = [(x + r, y + z) for r, z in outline] + [(x - r, y + z) for r, z in reversed(outline)]
    if high is not None:
        pts = below(pts, y + high)
    if low is not None:
        pts = [(a, -b) for a, b in below([(a, -b) for a, b in pts], -(y + low))]
    return pts


def liquid(c, piece, high, low=None, fill=PALE, line=WATER, layer=None):
    """Colour a vessel of ch.glass between two heights over its floor, and draw the surface."""
    c.path(ring(piece.outline, piece.at, low, high), closed=True, color=None, fill=fill)
    r = max(abs(a - piece.at[0]) for a, b in ring(piece.outline, piece.at, None, high) if abs(b - piece.at[1] - high) < 1e-6)
    c.segment((piece.at[0] - r, piece.at[1] + high), (piece.at[0] + r, piece.at[1] + high), color=line, width=0.8)


def flask(c, at, capacity=100, volume=None, fill=PALE, over=0.0, line=WATER):
    """A volumetric flask with `volume` mL in it, or filled to the ring and `over` cm above it."""
    p = ch.glass.volumetric_flask(c, at, capacity)
    mark = p.port("mark")[1] - p.at[1]
    if volume != 0:
        liquid(c, p, mark + over if volume is None else ch.glass.level(p.outline, volume), fill=fill, line=line)
    r = p.outline[-1][0]
    c.segment((at[0] - 1.35 * r, at[1] + mark), (at[0] + 1.35 * r, at[1] + mark), width=1.1)
    return p


def turned(points, at, angle):
    """Points of a vessel with its lip at (0, 0), turned by `angle` degrees and moved to `at`."""
    a = math.radians(angle)
    return [(at[0] + u * math.cos(a) - v * math.sin(a), at[1] + u * math.sin(a) + v * math.cos(a)) for u, v in points]


def tilted(c, lip, angle, w=4.9, h=6.0, fill=DEEP, level=None):
    """A beaker on the right that pours over its lip on the left. angle is the turn from upright; the surface of the
    liquid goes through the lip or lies at the height `level`."""
    body = turned([(0, 0), (0, -h), (w, -h), (w, 0)], lip, angle)
    wet = below(body, lip[1] if level is None else level)
    if len(wet) > 2 and fill:
        c.path(wet, closed=True, color=None, fill=fill)
        top = sorted(p for p in wet if abs(p[1] - (lip[1] if level is None else level)) < 1e-6)
        if len(top) > 1:
            c.segment(top[0], top[-1], color=WATER, width=0.8)
    c.path(body, width=1.0)
    c.path(turned([(0, 0), (-0.35, 0.15)], lip, angle), width=1.0)
    return body


def rod(c, p, q, r=0.16):
    """A glass rod from p to q."""
    c.path(ch.glass.tube(p, q, r), closed=True, fill="white", width=0.8)


def funnel(c, at, w=2.6, stem=4.0, r=0.32):
    """A funnel whose cone ends at `at`; the stem goes down from there."""
    x, y = at
    for s in (-1, 1):
        c.path([(x + s * w, y + 1.35 * w), (x + s * r, y), (x + s * r, y - stem)], width=1.0)


def dropper(c, tip, length=7.0, fill=PALE, drop=None):
    """A glass dropper with a rubber bulb; its tip is at `tip`. drop is the distance of a drop below it."""
    x, y = tip
    out = [(x - 0.1, y), (x + 0.1, y), (x + 0.36, y + 1.6), (x + 0.36, y + 0.68 * length), (x - 0.36, y + 0.68 * length), (x - 0.36, y + 1.6)]
    c.path(below(out, y + 0.5 * length), closed=True, color=None, fill=fill)
    c.path(out, closed=True, width=0.9)
    c.rounded_rect(x - 0.52, y + 0.66 * length, x + 0.52, y + length, 0.45, fill=tint(PUSH, 0.45), color=PUSH, width=0.8)
    if drop is not None:
        falling(c, (x, y - drop))


def falling(c, p, r=0.23, fill=WATER):
    """A drop of 0.05 mL has a radius of 0.23 cm."""
    c.circle(p, r, fill=tint(fill, 0.35), color=fill, width=0.5)


assert abs(4 / 3 * math.pi * 0.23 ** 3 - 0.05) < 0.002


def wash_bottle(c, at, side=1, w=3.0, h=6.0):
    """A plastic wash bottle; its spout goes to the left with side=1. Gives the end of the spout."""
    x, y = at
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.5, fill=tint(STEEL, 0.9), width=0.9)
    c.path([(x - 0.44 * w, y + 0.25), (x + 0.44 * w, y + 0.25), (x + 0.44 * w, y + 0.62 * h), (x - 0.44 * w, y + 0.62 * h)], closed=True,
           color=None, fill=PALE)
    c.rounded_rect(x - 0.32 * w, y + h, x + 0.32 * w, y + h + 0.8, 0.15, fill=tint(STEEL, 0.5), width=0.9)
    tip = (x - side * (w / 2 + 2.4), y + h + 0.9)
    c.path([(x, y + h + 0.8), (x, y + h + 1.9), (x - side * 1.0, y + h + 2.2), tip], width=1.6, color=STEEL)
    return tip


def stopper(c, at, r=0.62, up=1):
    """A stopper in the mouth at `at`. up=-1 is for a flask that stands on its head."""
    x, y = at
    c.path([(x - 0.8 * r, y - up * 0.9), (x + 0.8 * r, y - up * 0.9), (x + 1.0 * r, y + up * 0.1), (x + 1.7 * r, y + up * 0.1),
            (x + 1.7 * r, y + up * 0.75), (x - 1.7 * r, y + up * 0.75), (x - 1.7 * r, y + up * 0.1), (x - 1.0 * r, y + up * 0.1)],
           closed=True, fill=tint(STEEL, 0.5), width=0.9)


def crumbs(c, x, y, w, h=None, colour=SALT):
    """A heap of salt with its middle at x, w wide."""
    heap(c, x, y, w, h, colour)


def outline_of(capacity):
    """The outline of a volumetric flask as [(radius, height), ...], and the height of its ring."""
    p = ch.glass.volumetric_flask(Sketch(), (0, 0), capacity)
    return [(float(r), float(z)) for r, z in p.outline], float(p.port("mark")[1])


class Sketch:
    """Paper that keeps nothing: a vessel is drawn on it only for its shape."""

    def path(self, *a, **k):
        return None

    segment = path


def on_its_head(c, at, capacity=100, fill=DEEP, bubble=True):
    """A closed flask, turned over, with its stopper at `at`. The air of the neck stands under the floor of the belly, or is
    left out with bubble=False. Gives the height of the liquid."""
    shape, mark = outline_of(capacity)
    top = shape[-1][1]
    turned_shape = [(r, top - z) for r, z in reversed(shape)]
    air = ch.glass.volume(shape) - ch.glass.volume(shape, mark)
    high = ch.glass.level(turned_shape, ch.glass.volume(shape) - (air if bubble else 0.0))
    x, y = at
    c.path(ring(turned_shape, at, None, high), closed=True, color=None, fill=fill)
    c.path([(x + r, y + z) for r, z in turned_shape] + [(x - r, y + z) for r, z in reversed(turned_shape)], width=0.9)
    if bubble:
        r = max(abs(a - x) for a, b in ring(turned_shape, at, None, high) if abs(b - y - high) < 1e-6)
        c.segment((x - r, y + high), (x + r, y + high), color=WATER, width=0.8)
    c.segment((x - 1.3 * shape[-1][0], y + top - mark), (x + 1.3 * shape[-1][0], y + top - mark), width=1.1)
    stopper(c, (x, y), r=shape[-1][0], up=-1)
    return y + high


def neck_only(c, at, low, level=None, fill=DEEP, capacity=100):
    """The neck of a flask from `low` cm over the floor to its mouth, with the ring; the liquid stands at `level`."""
    shape, mark = outline_of(capacity)
    x, y = at
    r, top = shape[-1]
    if level is not None:
        c.path([(x - r, y + low), (x + r, y + low), (x + r, y + level), (x - r, y + level)], closed=True, color=None, fill=fill)
        c.segment((x - r, y + level), (x + r, y + level), color=WATER, width=0.8)
    for s in (-1, 1):
        c.segment((x + s * r, y + low), (x + s * r, y + top), width=0.9)
    if low < mark:
        c.segment((x - 1.35 * r, y + mark), (x + 1.35 * r, y + mark), width=1.1)
