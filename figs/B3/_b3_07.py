"""Drawings shared by the figures of B3 Chapter 7, in centimetres (_b3.page).

    at = strip(c, 0.3, 4.0, 12.9, 0.6)              the gene of insulin as a strip of paper, to scale
    curl(c, p, q, 0.5)                              the way of a pair of electrons, bent to the left of the way
    cells(c, 3.0, 4.0, "CATCAAGCAG", EXON)          letters in small fields; hot marks some of them
    o = ribose(c, 3.0, 4.0, "exon 1")               a sugar as a box with its places 5', 2' and 3'
    link(c, a, b)                                   a phosphate between two places
"""

import math

from _b3 import EDGE, GREY, PROTEIN, RNA, tint
from _b3_01 import words
from _b3_numbers import START, STOP, pieces

EXON, INTRON, BRANCH = PROTEIN, "#A16207", "#BE123C"
INKS = {"exon 1": "#0F6868", "exon 2": "#1D4ED8", "exon 3": "#86198F"}
PIECES = ("exon 1", "intron 1", "exon 2", "intron 2", "exon 3")


def box(c, x0, y0, x1, y1, fill, color, width=0.8, r=0.04):
    c.rounded_rect(x0, y0, x1, y1, min(r, abs(x1 - x0) / 2.1), fill=fill, color=color, width=width)


def strip(c, x, y, width, height, first=1, last=1431, scale=None, text=True, drop=()):
    """The gene as a strip with its five pieces; (x, y) is the left end of its middle line. drop leaves pieces out and closes the gap."""
    scale = scale or width / (last - first + 1)
    u, places = x, {}
    for name in PIECES:
        a, b = pieces()[name]
        if name in drop:
            continue
        w = (b - a + 1) * scale
        thin = name.startswith("intron")
        ink = INTRON if thin else INKS[name]
        c.polygon([(u, y - height / 2), (u + w, y - height / 2), (u + w, y + height / 2), (u, y + height / 2)], fill=tint(ink, 0.88 if thin else 0.6), color=ink, width=0.8)
        if text and not thin:
            s, t = max(a, START), min(b, STOP)
            if s < t:
                p, q = u + (s - a) * scale, u + (t - a + 1) * scale
                c.polygon([(p, y - height / 2), (q, y - height / 2), (q, y + height / 2), (p, y + height / 2)], fill=ink, color=ink, width=0.8)
        places[name] = (u, u + w)
        u += w
    return places


def curl(c, p, q, bend=0.4, colour=BRANCH, width=1.5, head=0.2, n=24):
    """A bent arrow from p to q, for a pair of electrons. bend is how far it goes to the left of the straight way."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    nx, ny = -(q[1] - p[1]) / d, (q[0] - p[0]) / d
    m = ((p[0] + q[0]) / 2 + 2 * bend * nx, (p[1] + q[1]) / 2 + 2 * bend * ny)
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]) for t in (k / n for k in range(n + 1))]
    e = math.hypot(q[0] - m[0], q[1] - m[1])
    ux, uy = (q[0] - m[0]) / e, (q[1] - m[1]) / e
    keep = [a for a in pts if (q[0] - a[0]) * ux + (q[1] - a[1]) * uy > 0.6 * head]
    c.path(keep, color=colour, width=width)
    c.polygon([q, (q[0] - head * ux - 0.42 * head * uy, q[1] - head * uy + 0.42 * head * ux), (q[0] - head * ux + 0.42 * head * uy, q[1] - head * uy - 0.42 * head * ux)], fill=colour, color=None)


def cells(c, x, y, letters, ink, hot=(), w=0.36, h=0.46, hot_ink=BRANCH):
    """Letters in small fields from left to right; (x, y) is the left end of the middle line. hot are the numbers of marked letters."""
    for k, a in enumerate(letters):
        on = k in hot
        c.polygon([(x + k * w, y - h / 2), (x + (k + 1) * w, y - h / 2), (x + (k + 1) * w, y + h / 2), (x + k * w, y + h / 2)],
                  fill=hot_ink if on else tint(ink, 0.82), color="white", width=0.8)
        words(c, x + (k + 0.5) * w, y, a, colour="white" if on else "ink")
    return x + len(letters) * w


def atom(c, x, y, name, colour="ink", r=0.17):
    c.circle((x, y), r, fill="white", color=None)
    words(c, x, y, name, colour=colour)


def bond(c, p, q, colour=EDGE, width=1.3, dash="solid"):
    c.segment(p, q, color=colour, width=width, dash=dash)


def phosphate(c, x, y, colour=EDGE, r=0.24, number=None):
    """A phosphate as a disc with P and a minus."""
    c.circle((x, y), r, fill=tint("#C2410C", 0.75), color="#C2410C", width=1.0)
    words(c, x, y, number or "P")


def ribose(c, x, y, name, ink, w=1.5, h=0.8):
    """A sugar as a box with its base in words. Gives the places where its oxygen atoms leave: 5' above, 3' below, 2' at the right."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.14, fill=tint(ink, 0.85), color=ink, width=1.1)
    words(c, x, y, name)
    return {"5": (x, y + h / 2), "3": (x, y - h / 2), "2": (x + w / 2, y), "2l": (x - w / 2, y)}


def arc(x0, x1, y, high, n=40, narrow=0.25):
    """A loop that stands on the points (x0, y) and (x1, y)."""
    m, half = (x0 + x1) / 2, (x1 - x0) / 2
    pts = []
    for k in range(n + 1):
        t = math.pi * k / n
        s = math.sin(t)
        pts.append((m - half * math.cos(t) * (1 + narrow * s), y + high * s ** 0.8))
    return pts


def attack(c, x0, left, right, below, state):
    """One step of splicing at its phosphate, in a panel of 6.6 cm from x0. left, right and below are (words, ink) of the three sugars.
    state says where the phosphate hangs and who has the H atom: "left>right" goes from the bond at the left to the attack from the right."""
    xp, y = x0 + 3.3, 5.35
    xo = {"left": x0 + 2.2, "right": x0 + 4.4}
    for side, (name, ink), s in (("left", left, -1), ("right", right, 1)):
        m = xo[side] + s * 1.24
        c.rounded_rect(m - 0.8, y - 0.62, m + 0.8, y + 0.62, 0.14, fill=tint(ink, 0.85), color=ink, width=1.1)
        for k, t in enumerate(name):
            words(c, m, y + 0.21 * (len(name) - 1) - 0.42 * k, t)
        bond(c, (xo[side], y), (m - s * 0.8, y))
    old, new = state.split(">") if ">" in state else (state, None)
    bond(c, (xp, y), (xo[old], y))
    bond(c, (xp, y), (xp, 2.95))
    for d in (-0.05, 0.05):
        bond(c, (xp + d, y), (xp - 0.42 + d, y + 1.05), width=1.0)
    bond(c, (xp, y), (xp + 0.42, y + 1.05))
    atom(c, xp - 0.45, y + 1.12, "O")
    atom(c, xp + 0.52, y + 1.12, "$O^-$", r=0.2)
    atom(c, xp, 4.25, "O")
    phosphate(c, xp, y)
    free = "right" if old == "left" else "left"
    bond(c, (xo[free], y), (xo[free], y + 0.8))
    atom(c, xo[free], y + 0.85, "H")
    for side in xo:
        atom(c, xo[side], y, "O", BRANCH if side == new else "ink")
    name, ink = below
    c.rounded_rect(xp - 1.25, 2.1, xp + 1.25, 2.95, 0.14, fill=tint(ink, 0.85), color=ink, width=1.1)
    words(c, xp, 2.52, name)
    words(c, xp + 0.25, 3.25, "5\u2032", colour="mutedtext")
    if new:
        s = 1 if new == "right" else -1
        curl(c, (xo[new] - 0.06 * s, y - 0.22), (xp + 0.27 * s, y - 0.12), 0.42 * s)
        curl(c, (xp - 0.62 * s, y + 0.02), (xo[old] - 0.02 * s, y + 0.24), -0.42 * s)
    return xp, y, xo


__all__ = ["BRANCH", "EXON", "GREY", "INKS", "INTRON", "PIECES", "RNA", "arc", "atom", "attack", "bond", "box", "cells", "curl", "phosphate", "ribose", "strip"]
