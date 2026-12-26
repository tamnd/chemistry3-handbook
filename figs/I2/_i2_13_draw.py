"""I2, Chapter 13: small drawings that many figures of the chapter share. A crystal from its measured places, a flat ring with two hands of
oxygen, a claw round a large ion, water with a free place, an arrow that goes both ways."""

import math

from _i2 import STRUT
from _i2_04 import seen
from _i2_11_draw import EDGE, SEA, SHORE, WATER_HUE, arrow, panel                       # noqa: F401

from chb.figlib import tint

ATOM = {"C": "#64748B", "N": "#1D4ED8", "O": "#C2410C", "P": "#7C3AED", "Pt": "#475569", "Gd": "#475569", "Fe": "#475569"}
INK, PAPER, FIBRE = "#2B2530", "#F5ECD7", "#C8AE7E"
OXYGEN, LIGAND, IRON2, IRON3 = "#C2410C", "#1D4ED8", "#0F6868", "#7C2D12"
CHAIN, RING = "#BE123C", "#0F6868"


def turned(atoms, up, front):
    """The atoms with the direction up on the z axis and front as near to the reader (x) as it goes."""
    def unit(v):
        d = math.hypot(*v)
        return tuple(t / d for t in v)

    def dot(a, b):
        return sum(s * t for s, t in zip(a, b))

    z = unit(up)
    x = unit(tuple(f - dot(front, z) * t for f, t in zip(front, z)))
    y = (z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0])
    return {k: (dot(p, x), dot(p, y), dot(p, z)) for k, p in atoms.items()}


def crystal(c, o, metal, atoms, bonds, hands, turn, tilt, scale, r=0.2, rm=0.36, letters=True, small=0.07, hue=None):
    """A complex from its measured places in pm. hands are the atoms at the metal, tied to it with thin lines. The nearer things are drawn later.
    Gives the places on the page."""
    at = {k: seen(p, turn, tilt) for k, p in atoms.items()}
    spot = {k: (o[0] + scale * x * (1 + z / 3500), o[1] + scale * y * (1 + z / 3500)) for k, (x, y, z) in at.items()}
    things = [(0.0, "metal", None)]
    for a, b in bonds:
        things.append(((at[a][2] + at[b][2]) / 2 - 8, "bond", (a, b)))
    for a in hands:
        things.append((at[a][2] / 2 + (-6 if at[a][2] < 0 else 6), "hand", a))
    for a in atoms:
        things.append((at[a][2], "atom", a))
    for z, what, who in sorted(things, key=lambda t: (t[0], str(t[2]))):
        if what == "metal":
            c.circle(o, rm, fill="#CBD5E1", color=EDGE, width=1.2)
            if metal:
                c.label(o, rf"\mathrm{{{metal}}}", pos="center", gap=0, size="footnotesize", tick=True)
        elif what == "bond":
            p, q = spot[who[0]], spot[who[1]]
            d = math.dist(p, q) or 1.0
            s, t = ((small if k[0] == "C" else r) for k in who)
            if d > s + t:                                    # from edge to edge, so that no white covers an atom
                a = (p[0] + s * (q[0] - p[0]) / d, p[1] + s * (q[1] - p[1]) / d)
                b = (q[0] - t * (q[0] - p[0]) / d, q[1] - t * (q[1] - p[1]) / d)
                c.segment(a, b, color="white", width=4.2)
                c.segment(p if who[0][0] == "C" else a, q if who[1][0] == "C" else b, color="#64748B" if z > -60 else "#A3AFBF", width=2.0)
        elif what == "hand":
            d = math.dist(o, spot[who]) or 1.0
            if d > rm:
                p = (o[0] + rm * (spot[who][0] - o[0]) / d, o[1] + rm * (spot[who][1] - o[1]) / d)
                e = (spot[who][0] - r * (spot[who][0] - o[0]) / d, spot[who][1] - r * (spot[who][1] - o[1]) / d)
                if d > rm + r:
                    c.segment(p, e, color="ink", width=1.0)
        else:
            kind = who[0]
            tone = (hue or {}).get(who, ATOM[kind])
            if kind == "C":
                c.circle(spot[who], small, fill=tint(tone, 0.35), color=tone, width=0.8)
            else:
                c.circle(spot[who], r, fill=tint(tone, 0.72 if z > -60 else 0.85), color=tone, width=1.0)
                if letters:
                    c.label(spot[who], rf"\mathrm{{{kind}}}", pos="center", gap=0, size="scriptsize", tick=True)
    return spot


def gall(c, o, far, way, s=0.42, r=0.17, letters=True, hue=LIGAND, rest=True):
    """A flat ring of carbon with two neighbouring oxygens. The middle of the two oxygens is far away from o in the direction way (degrees), so that
    both reach it. Gives the two places of the oxygens and the middle of the ring."""
    a = math.radians(way)
    u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    put = lambda p, q: (o[0] + p * u[0] + q * v[0], o[1] + p * u[1] + q * v[1])
    mid = far + 0.9 * s + s * math.cos(math.radians(30))
    corners = [put(mid + s * math.cos(math.radians(30 + 60 * k)), s * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    c.polygon(corners, fill=tint(hue, 0.86), color=hue, width=1.3)
    c.circle(put(mid, 0), 0.52 * s, fill=None, color=hue, width=0.7)
    hands = [put(far, 0.75 * s), put(far, -0.75 * s)]
    for hand, corner in zip(hands, (corners[2], corners[3])):
        c.segment(hand, corner, color=hue, width=1.3)
    if rest:
        c.segment(corners[0], put(mid + 1.45 * s, 0.85 * s), color=hue, width=1.1)
    for p in hands:
        c.circle(p, r, fill=tint(OXYGEN, 0.74), color=OXYGEN, width=1.0)
        if letters:
            c.label(p, r"\mathrm{O}", pos="center", gap=0, size="scriptsize", tick=True)
    return hands, put(mid, 0)


def disc(c, p, word, r=0.34, fill="#CBD5E1", hue=EDGE, size="footnotesize"):
    c.circle(p, r, fill=fill, color=hue, width=1.1)
    if word:
        c.label(p, rf"\mathrm{{{word}}}", pos="center", gap=0, size=size, tick=True)


def water(c, p, r=0.17, hue=WATER_HUE, word="W"):
    """One molecule of water as a disc with its letter."""
    c.circle(p, r, fill="white", color=hue, width=1.0)
    if word:
        c.text(p, STRUT + word, gap=0, color=hue, size="scriptsize")


def wave(c, p, q, hue, n=5, high=0.13, width=1.5):
    """Light: a wavy line from p to q with a head."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    end = d - 0.28
    pts = [(p[0] + t * u[0] - high * math.sin(2 * math.pi * n * t / end) * u[1], p[1] + t * u[1] + high * math.sin(2 * math.pi * n * t / end) * u[0])
           for t in (end * k / (16 * n) for k in range(16 * n + 1))]
    c.path(pts, color=hue, width=width)
    c.arrow(pts[-1], q, color=hue, width=width)


def curl(c, p, q, bulge, hue="ink", width=1.4, head=True, dash="solid", n=24):
    """A bent arrow from p to q; bulge is how far its middle stands to the left of the line."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    top = ((p[0] + q[0]) / 2 - 2 * bulge * u[1], (p[1] + q[1]) / 2 + 2 * bulge * u[0])
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * top[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * top[1] + t * t * q[1])
           for t in (k / n for k in range(n + 1))]
    c.path(pts[:-2] if head else pts, color=hue, width=width, dash=dash)
    if head:
        c.arrow(pts[-4], pts[-1], color=hue, width=width)


def person(c, x, y, h=2.2, hue="#475569", arm=None):
    """A person as a sign: a head and a coat. (x, y) is between the feet. arm is the place of a hand."""
    c.circle((x, y + 0.88 * h), 0.11 * h, fill=tint(hue, 0.7), color=hue, width=1.2)
    c.polygon([(x - 0.2 * h, y), (x + 0.2 * h, y), (x + 0.12 * h, y + 0.74 * h), (x - 0.12 * h, y + 0.74 * h)], fill=tint(hue, 0.55), color=hue, width=1.2)
    if arm:
        c.segment((x + (0.1 if arm[0] > x else -0.1) * h, y + 0.62 * h), arm, color=hue, width=3.0)
        c.circle(arm, 0.045 * h, fill=tint(hue, 0.7), color=hue, width=1.0)
