"""Shared by the figures of P4, Chapter 13: the ruler of times, a tube with ages, the way home after a push, a cell, lamps, bands.

What is used up is blue, what forms is orange, the hidden substance is purple, as in the whole volume. A push is red on each page.
Each number that stands in the text too is compared with it by an `assert`. Points that are not measured are open rings.
"""

from _p4_10 import (BACK, FILL, FORMED, FORWARD, FULL, GREY, HIDDEN, UNDER, USED, WIDE, ball, card, dots, frame, lines, math, np, page, pill,
                    pl, pt, ring, rings, tint, way)

PUSH = BACK
LIGHT = "#B7791F"
K1, KB = 1.0e6, 1.0e3                                  # ex:jum-two-constants, L/(mol s) and 1/s


def rate_home(s, k1=K1, kb=KB):
    """1/tau in 1/s for the sum s of A and B in mol/L, eq:jum-relaxation."""
    return k1 * s + kb


def left(u, p, third=1 / 3):
    """The part of a push that is left after u = t/tau. p is the push as a part of [A], in the case [A] = [B] = Kd."""
    e = math.exp(-u)
    return e / (1 + third * p * (1 - e))


assert [round(left(1, p), 3) for p in (0.01, 0.05, 0.10, 0.30, -0.30, 1.0)] == [0.367, 0.364, 0.360, 0.346, 0.393, 0.304]


def tube(c, x0, x1, y, r, color="ink", fill=None, width=1.1):
    """A tube that lies, open at both ends."""
    if fill:
        c.polygon([(x0, y - r), (x1, y - r), (x1, y + r), (x0, y + r)], fill=fill, color=None, layer=UNDER)
    for s in (-1, 1):
        c.segment((x0, y + s * r), (x1, y + s * r), color=color, width=width)


def fade(c, x0, x1, y, r, colour, strength, n=40):
    """A liquid whose colour changes along the tube. strength(u) goes from 0 to 1, u from 0 to 1."""
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n + 0.01
        c.polygon([(a, y - r), (b, y - r), (b, y + r), (a, y + r)], fill=tint(colour, 1 - 0.8 * strength((i + 0.5) / n)), color=None, layer=UNDER)


def syringe(c, x, y, length, r, out, colour, piston=0.35):
    """A syringe that lies. The outlet is at (x, y); out = 1 when it points to the right. piston is the empty part behind."""
    s = -out
    a, b = x + s * 0.45, x + s * (0.45 + length)
    q = b - s * piston * length
    c.polygon([(a, y - r), (q, y - r), (q, y + r), (a, y + r)], fill=tint(colour, 0.6), color=None, layer=UNDER)
    c.path([(b, y + r), (a, y + r), (a, y + 0.1), (x, y + 0.1)], width=1.1)
    c.path([(b, y - r), (a, y - r), (a, y - 0.1), (x, y - 0.1)], width=1.1)
    c.segment((q, y - r), (q, y + r), width=2.2)
    e = b + s * 0.35
    c.segment((q, y), (e, y), width=1.6)
    c.segment((e, y - 0.8 * r), (e, y + 0.8 * r), width=1.8)
    return e


def bulb(c, x, y, r=0.32, color=LIGHT, rays=True):
    """A lamp as a round thing with rays."""
    c.circle((x, y), r, n=40, color=color, fill=tint(color, 0.6), width=1.1)
    if rays:
        for a in range(0, 360, 45):
            u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
            c.segment((x + 1.3 * r * u, y + 1.3 * r * v), (x + 1.75 * r * u, y + 1.75 * r * v), color=color, width=0.9)


def beam(c, p, q, r=0.09, color=LIGHT, arrow=True):
    """A ray of light from p to q as a wide line with a tip."""
    c.path([p, q], color=color, width=2.0, arrow="->" if arrow else "")


def detector(c, x, y, w=0.55, h=0.9):
    c.rounded_rect(x, y - h / 2, x + w, y + h / 2, 0.08, color="ink", fill=tint("ink", 0.75), width=1.0)
    c.segment((x, y - 0.3 * h), (x, y + 0.3 * h), color="ink", width=2.2)


def cell(c, x, y, w, h, colour, light=0.7):
    """A small open cell with a liquid, its foot at the middle (x, y)."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.8 * h), (x - w / 2, y + 0.8 * h)], fill=tint(colour, light), color=None, layer=UNDER)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.2)


def band(x, at, width, height):
    return height * math.exp(-0.5 * ((x - at) / width) ** 2)


LIFE = 2.0                                             # µs, the life of the hidden substance of sec:the-flash
PARENT, BETWEEN, END = 420, 530, 640                   # nm, invented


def spectrum(x, t):
    """The invented row of fig:jum-flash-delay: t in µs after the flash, None before it."""
    gone = 0.0 if t is None else 0.45
    e = 0.0 if t is None else math.exp(-t / LIFE)
    return (band(x, PARENT, 26, 1 - gone) + band(x, BETWEEN, 22, 2 * gone * e * 0.85)
            + band(x, END, 28, 2 * gone * (0.0 if t is None else 1 - e) * 0.75))


__all__ = [
    "BACK", "BETWEEN", "END", "FILL", "FORMED", "FORWARD", "FULL", "GREY", "HIDDEN", "K1", "KB", "LIFE", "LIGHT", "PARENT", "PUSH", "UNDER",
    "USED", "WIDE", "ball", "band", "beam", "bulb", "card", "cell", "detector", "dots", "fade", "frame", "left", "lines", "math", "np", "page",
    "pill", "pl", "pt", "rate_home", "ring", "rings", "spectrum", "syringe", "tint", "tube", "way",
]
