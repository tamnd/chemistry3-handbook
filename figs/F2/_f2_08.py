"""Shared by the figures of F2, Chapter 8: a still in centimetres of the real thing, and the numbers of two liquids that boil together."""

import math

from _f2_05 import DEEP, GOOD, PALE, PUSH, STEEL, WATER, falling, liquid, tint  # noqa: F401

from chb.figlib import chem as ch

DYE = "#1F5FB4"                      # water with a blue food colour
R = 8.314                            # J/(mol K)

# Young 1903, Table 36, column I: 100 g of benzene and 100 g of toluene, one distillation. The end of each step in degrees, and the grams of it.
YOUNG = [(89.2, 9.75), (92.2, 51.8), (95.4, 28.85), (98.6, 21.2), (101.6, 12.8), (104.6, 11.45), (107.6, 14.15), (109.6, 13.45), (110.6, 24.9)]
LEFT = 10.9                          # g of toluene in the flask at the end
assert abs(sum(g for _, g in YOUNG) + LEFT - 199.25) < 0.01
BENZENE, TOLUENE = 80.2, 110.6


def young_curve():
    """The points (grams collected, temperature); the thermometer went almost at once to 86 degrees."""
    out, g = [(0.0, 86.0)], 0.0
    for t, more in YOUNG:
        g += more
        out.append((g, t))
    return out


# ------------------------------------------------------------------------------- two liquids of one family, an estimate
TROUTON = 10.5                       # heat of vaporization over R T_b, about the same for liquids without hydrogen bonds


def boils_at(x, ta, tb):
    """The temperature in K at which a mixture with the share x of the liquid A boils (law of Raoult, rule of Trouton)."""
    lo, hi = min(ta, tb), max(ta, tb)
    for _ in range(60):
        m = (lo + hi) / 2
        p = x * math.exp(TROUTON * (1 - ta / m)) + (1 - x) * math.exp(TROUTON * (1 - tb / m))
        lo, hi = (m, hi) if p < 1 else (lo, m)
    return m


def in_vapour(x, ta, tb):
    """The share of A in the vapour over that mixture."""
    return x * math.exp(TROUTON * (1 - ta / boils_at(x, ta, tb)))


assert abs(in_vapour(0.5, 330.0, 338.35) - 1.33 / 2.33) < 0.01 and abs(in_vapour(0.5, 353.35, 383.75) - 2.5 / 3.5) < 0.01


def one_distillation(x, ta, tb, n=4000):
    """A simple distillation in n small steps: (share collected, temperature of the vapour in degrees, share of A in it)."""
    a, b, out = x, 1 - x, []
    for i in range(n - 1):
        y = in_vapour(a / (a + b), ta, tb)
        out.append((i / n, boils_at(y, ta, tb) - 273.15, y))
        a, b = a - y / n, b - (1 - y) / n
        if a <= 0 or b <= 0:
            break
    return out


# --------------------------------------------------------------------------------------------------------- the still
def bath(c, x=0.0, floor=-0.8, w=12.0, h=5.0, level=3.9, colour=STEEL):
    """A bath with its floor at `floor`, on a hot plate."""
    c.path([(x - w / 2, floor), (x + w / 2, floor), (x + w / 2, floor + level), (x - w / 2, floor + level)], closed=True, color=None, fill=tint(colour, 0.82))
    c.segment((x - w / 2, floor + level), (x + w / 2, floor + level), color=colour, width=0.7)
    c.path([(x - w / 2 - 0.3, floor + h + 0.1), (x - w / 2, floor + h - 0.2), (x - w / 2, floor), (x + w / 2, floor), (x + w / 2, floor + h - 0.2), (x + w / 2 + 0.3, floor + h + 0.1)], width=1.0)
    ch.glass.heater(c, (x, floor - 0.05), width=0.92 * w, height=1.9)


def jack(c, x, top, floor, w=9.0):
    """A table that goes up and down, with its top at `top`."""
    c.path([(x - w / 2, top - 0.4), (x + w / 2, top - 0.4), (x + w / 2, top), (x - w / 2, top)], closed=True, fill=tint(STEEL, 0.6), width=0.8)
    c.path([(x - w / 2, floor), (x + w / 2, floor), (x + w / 2, floor + 0.4), (x - w / 2, floor + 0.4)], closed=True, fill=tint(STEEL, 0.6), width=0.8)
    for s in (-1, 1):
        c.segment((x - s * 0.4 * w, floor + 0.4), (x + s * 0.4 * w, top - 0.4), color=STEEL, width=1.8)
    c.circle((x, (top + floor) / 2), 0.3, fill=STEEL, color=STEEL, width=0.5)


def rod(c, x, floor, top, foot=2.6):
    """A stand that is seen from the front: a rod on a plate."""
    c.path([(x - foot, floor), (x + foot, floor), (x + foot, floor + 0.6), (x - foot, floor + 0.6)], closed=True, fill=tint(STEEL, 0.75), width=0.7)
    c.segment((x, floor + 0.6), (x, top), color=tint(STEEL, 0.2), width=2.4)


def grip(c, p, w=2.0, h=0.7, angle=0.0, colour=STEEL):
    """The jaws of a clamp that lie over the glass at p."""
    a = math.radians(angle)
    pts = [(p[0] + u * math.cos(a) - v * math.sin(a), p[1] + u * math.sin(a) + v * math.cos(a)) for u, v in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    c.path(pts, closed=True, fill=tint(colour, 0.35), color=colour, width=0.8)


def block(c, x, top, floor, w=6.0):
    """A block of wood under a receiver."""
    c.path([(x - w / 2, floor), (x + w / 2, floor), (x + w / 2, top), (x - w / 2, top)], closed=True, fill=tint("#8A6A2F", 0.7), color="#8A6A2F", width=0.8)


class Still:
    """What a figure needs to know of a still that has been drawn."""


BOTTOM = -7.4                        # the bench
SLOPE, LONG = 18.0, 12.5


def still(c, *, capacity=250, inside=110, colour=DYE, collected=12, pale=WATER, stands=True, heat=True, receiver=True, condenser=True, drop=True, floor=BOTTOM, strength=0.45):
    """The whole apparatus with the lowest point of the flask at (0, 0). Gives the places of its parts."""
    s = Still()
    f = ch.glass.round_flask(Paper(), (0, 0), capacity)
    joint = f.port("mouth")
    d = (math.cos(math.radians(SLOPE)), -math.sin(math.radians(SLOPE)))
    mid = (joint[0] + (4.0 + LONG / 2) * d[0], joint[1] + 3.4 + (4.0 + LONG / 2) * d[1])
    if heat:
        jack(c, 0, -2.8, floor)
        bath(c)
    if stands:
        rod(c, -8.6, floor, joint[1] + 3.6)
        if condenser:
            rod(c, mid[0] - 1.6, floor, mid[1] + 3.4)
        y = joint[1] - 1.3
        c.segment((-8.6, y), (-1.0, y), color=STEEL, width=1.8)
        c.rounded_rect(-9.1, y - 0.5, -8.1, y + 0.5, 0.1, fill=STEEL, color=STEEL)
    f = ch.glass.round_flask(c, (0, 0), capacity)
    if inside:
        liquid(c, f, ch.glass.level(f.outline, inside), fill=tint(colour, strength), line=colour)
    s.flask, s.joint = f, joint
    if condenser:
        if receiver:
            end = ch.glass.still(Paper(), joint, slope=SLOPE, condenser=LONG).port("end")
            low = end[1] - 6.6
            block(c, end[0], low, floor)
            s.receiver = ch.glass.conical_flask(c, (end[0], low), 100, liquid=collected, colour=pale)
        p = ch.glass.still(c, joint, slope=SLOPE, condenser=LONG)
        s.parts, s.end = p, p.port("end")
        s.arm, s.water_in, s.water_out = p.port("head"), p.port("water in"), p.port("water out")
        s.mid, s.along = mid, d
        if receiver and drop:
            falling(c, (s.end[0], s.end[1] - 1.3), r=0.27, fill=pale)
    if stands:
        grip(c, (0, joint[1] - 1.3), w=2.7)
        if condenser:
            q = (mid[0] - 1.6, mid[1] + 1.6 * math.tan(math.radians(SLOPE)))
            grip(c, q, w=0.9, h=3.6, angle=-SLOPE)
            s.second = q
    s.first = (0, joint[1] - 1.3)
    return s


class Paper:
    """Paper that keeps nothing, for the shape of a vessel."""

    def path(self, *a, **k):
        return None

    segment = circle = rounded_rect = path


def note(c, at, words, p, pos="right", **kw):
    """Words at `at` with a thin line to the point p."""
    c.segment(at, p, color="muted", width=0.5)
    c.text(at, words, pos=pos, **kw)


def number(c, at, n, r=0.85, p=None):
    """A number in a circle, with a line to the part at p."""
    if p is not None:
        c.segment(at, p, color="muted", width=0.6)
    c.circle(at, r, fill="white", color="ink", width=0.8)
    c.text(at, str(n), gap=0, size="footnotesize")
