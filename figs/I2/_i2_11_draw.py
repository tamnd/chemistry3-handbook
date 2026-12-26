"""I2, Chapter 11: small drawings that many figures of the chapter share. Flat ions with six or four seats, free hands, bars for a gain."""

import math

from _i2 import STRUT
from _i2_11 import AMM, ENN, FREE_HUE, HEAT_HUE

from chb.figlib import tint

EDGE, SEA, SHORE = "#475569", "#F8FAFC", "#94A3B8"
WATER_HUE = "#0E7490"
ACID = "#C2410C"


def seat(x, y, r, k, n=6, turn=0.0):
    a = 2 * math.pi * k / n + math.radians(turn)
    return x + r * math.sin(a), y + r * math.cos(a)


def dot(c, p, hue, r=0.13, empty=False):
    c.circle(p, r, fill="white" if empty else hue, color=hue, width=0.9)


def bow(p, q, about, bulge=1.5, n=20):
    """The points of a chain between two hands, on the side away from about."""
    mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d = math.dist(mid, about) or 1.0
    top = (mid[0] + bulge * math.dist(p, q) * (mid[0] - about[0]) / d, mid[1] + bulge * math.dist(p, q) * (mid[1] - about[1]) / d)
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * top[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * top[1] + t * t * q[1])
            for t in (k / n for k in range(n + 1))]


def flat(c, x, y, r, taken, seats=6, chains=(), word="Ni", hub=0.4, size=0.2, turn=0.0, empty="#94A3B8", bulge=0.85):
    """A flat ion: a disc for the metal and its seats round it. taken is a list with a colour or None for each seat, chains a list of
    (seat, seat, colour). There are no angles in it."""
    pts = [seat(x, y, r, k, seats, turn) for k in range(seats)]
    for k, hue in enumerate(taken):
        c.segment(seat(x, y, hub * r, k, seats, turn), seat(x, y, r - size * r, k, seats, turn), color=hue or empty, width=1.0,
                  dash="solid" if hue else "dotted")
    for a, b, hue in chains:
        c.path(bow(pts[a], pts[b], (x, y), bulge), color=hue, width=1.8)
    c.circle((x, y), hub * r, fill="#CBD5E1", color=EDGE, width=1.0)
    if word:
        c.label((x, y), rf"\mathrm{{{word}}}", pos="center", size="footnotesize", tick=True)
    for p, hue in zip(pts, taken):
        c.circle(p, size * r, fill=hue or "white", color=hue or empty, width=0.9)
    return pts


def six(c, x, y, r, kind, word="Ni"):
    """Nickel with six ammonia, three en or six water."""
    if kind == "en":
        return flat(c, x, y, r, [ENN] * 6, chains=[(0, 1, ENN), (2, 3, ENN), (4, 5, ENN)], word=word)
    return flat(c, x, y, r, [AMM if kind == "NH3" else WATER_HUE] * 6, word=word)


def en(c, x, y, s=0.5, turn=0.0, r=0.13, hue=ENN):
    """One free en: two hands and a bow between them."""
    a = math.radians(turn)
    p, q = (x - s * math.cos(a), y - s * math.sin(a)), (x + s * math.cos(a), y + s * math.sin(a))
    under = (x + math.sin(a), y - math.cos(a))
    c.path(bow(p, q, under, 0.5), color=hue, width=1.8)
    dot(c, p, hue, r)
    dot(c, q, hue, r)


def panel(c, x0, y0, x1, y1, fill=SEA, hue=SHORE):
    c.rounded_rect(x0, y0, x1, y1, 0.14, fill=fill, color=hue, width=0.9)


def arrow(c, x0, x1, y, words=""):
    c.arrow((x0, y), (x1, y), color="ink", width=1.6)
    if words:
        c.text(((x0 + x1) / 2, y + 0.38), STRUT + words, gap=0, color="mutedtext")


def bars(c, x0, scale, y, heat, freedom, h=0.3, numbers=True):
    """Two bars from the line x0: heat above, freedom below. Values in kJ/mol that help the ligand with rings go to the right."""
    for value, hue, at in ((heat, HEAT_HUE, y + 0.04), (freedom, FREE_HUE, y - h - 0.04)):
        a, b = sorted((x0, x0 + scale * value))
        c.rounded_rect(a, at, b, at + h, 0.02, fill=tint(hue, 0.35 if value >= 0 else 0.75), color=hue, width=0.9)
        if numbers:
            word = f"{value:+.1f}".replace("-", "−")
            c.label((b + 0.1 if value >= 0 else a - 0.1, at + h / 2), word.replace("−", "-"), pos="right" if value >= 0 else "left", gap=0, size="footnotesize",
                    tick=True, color=hue)


def key(c, x, y, gap=2.4):
    """The two colours of the bars, with their words."""
    for k, (word, hue) in enumerate((("heat", HEAT_HUE), ("freedom", FREE_HUE))):
        c.rounded_rect(x + gap * k, y - 0.13, x + gap * k + 0.4, y + 0.13, 0.02, fill=tint(hue, 0.35), color=hue, width=0.9)
        c.text((x + gap * k + 0.55, y), STRUT + word, pos="right", gap=0, color=hue)
