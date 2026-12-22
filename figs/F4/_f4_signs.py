"""Signs for F4, Chapter 2: the circles of Dalton, the old signs of the seven metals, a formula cut into its symbols, and two
kitchen scales. One unit of the canvas is one centimetre."""

import math
import os

import yaml
from _f4_tags import COUNT, MARK, MINUS, PLUS, STRUT, cross, hook, page, tag, tint, word

from chb.figlib import chem as ch

INKY = 1.6
with open(os.path.join(os.path.dirname(__file__), "..", "..", "elements.yaml"), encoding="utf-8") as _f:
    TABLE = {e["symbol"]: e for e in yaml.safe_load(_f)}
NAME = {s: e["name_en"] for s, e in TABLE.items()}


def mass(formula):
    """The molar mass of a formula in g/mol, from the abridged standard atomic weights."""
    return sum(float(TABLE[s]["weight"]["abridged"]) * n for s, n in ch.atoms_of(formula).items())


def odd(symbol):
    """True when the letters of the symbol do not stand in this order in the English name, the first letter first."""
    name, at = NAME[symbol], 0
    for k, letter in enumerate(symbol.lower()):
        at = name.find(letter, at)
        if at < 0 or (k == 0 and at):
            return True
        at += 1
    return False


def dalton(c, x, y, name, r=0.42):
    """The mark that Dalton printed in 1808 for an element, on a circle with its middle at (x, y)."""
    c.circle((x, y), r, fill="ink" if name == "carbon" else "white", color="ink", width=2.0)
    if name == "hydrogen":
        c.circle((x, y), 0.13 * r, n=20, fill="ink", color="ink", width=0.5)
    elif name == "nitrogen":
        c.segment((x, y - r), (x, y + r), width=1.8)
    elif name == "sulfur":
        c.segment((x, y - r), (x, y + r), width=1.8)
        c.segment((x - r, y), (x + r, y), width=1.8)
    elif name not in ("carbon", "oxygen"):
        raise ValueError(f"no sign for {name}")


def row(c, x, y, names, r=0.42):
    """Signs that touch, in a row with its middle at (x, y)."""
    for k, n in enumerate(names):
        dalton(c, x + (2 * k - len(names) + 1) * r, y, n, r)


def curve(x, y, r, a0, a1, n=30):
    """The points of a part of a circle, from the angle a0 to a1 in degrees."""
    return [(x + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), y + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


def planet(c, x, y, metal, s=1.0):
    """The old sign of a metal, about 1.2 s high, with its middle at (x, y)."""
    def line(*pts):
        c.path([(x + s * u, y + s * v) for u, v in pts], width=INKY)

    def ring(u, v, r):
        c.path(curve(x + s * u, y + s * v, s * r, 0, 360, 60), width=INKY, closed=True)

    if metal == "gold":
        ring(0, 0, 0.42)
        c.circle((x, y), 0.06 * s, n=20, fill="ink", color="ink", width=0.5)
    elif metal == "silver":
        outer = curve(x - 0.05 * s, y, 0.48 * s, -110, 110)
        inner = curve(x - 0.33 * s, y, 0.47 * s, 73.5, -73.5)
        c.path(outer + inner, width=INKY, closed=True)
    elif metal in ("mercury", "copper"):
        ring(0, 0.18, 0.27)
        line((0, -0.09), (0, -0.62))
        line((-0.22, -0.36), (0.22, -0.36))
        if metal == "mercury":
            c.path(curve(x, y + 0.68 * s, 0.24 * s, 180, 360), width=INKY)
    elif metal == "iron":
        ring(-0.12, -0.14, 0.32)
        line((0.107, 0.087), (0.48, 0.46))
        line((0.2, 0.48), (0.5, 0.48), (0.5, 0.18))
    elif metal == "tin":
        c.path(curve(x - 0.2 * s, y + 0.25 * s, 0.25 * s, 150, -60) + [(x - 0.42 * s, y - 0.25 * s), (x + 0.45 * s, y - 0.25 * s)], width=INKY)
        line((0.25, 0.5), (0.25, -0.6))
    elif metal == "lead":
        line((-0.2, 0.6), (-0.2, -0.45))
        line((-0.42, 0.38), (0.05, 0.38))
        c.path(curve(x + 0.03 * s, y + 0.0 * s, 0.23 * s, 170, -40) + curve(x + 0.12 * s, y - 0.42 * s, 0.17 * s, 130, 330), width=INKY)
    else:
        raise ValueError(f"no sign for {metal}")


def cut(formula):
    """The symbols of a formula with their numbers: "SnO2" gives [("Sn", 1), ("O", 2)]. A capital letter begins a symbol and
    a small letter goes on with it. This is the rule of the text, and nothing else is used."""
    out = []
    for sign in formula:
        if sign.isupper():
            out.append([sign, ""])
        elif sign.islower():
            out[-1][0] += sign
        elif sign.isdigit():
            out[-1][1] += sign
        else:
            raise ValueError(f"{sign!r} in {formula}")
    return [(s, int(n or 1)) for s, n in out if NAME[s]]


def scale(c, x, y, words, w=4.2):
    """A flat kitchen scale with its foot at y and its middle at x. Gives the height of its plate."""
    c.polygon([(x - 0.42 * w, y), (x + 0.42 * w, y), (x + 0.36 * w, y + 0.95), (x - 0.36 * w, y + 0.95)], fill=tint("muted", 0.75), width=1.0)
    c.rounded_rect(x - 0.24 * w, y + 0.17, x + 0.24 * w, y + 0.78, 0.06, fill="white", width=0.8)
    c.text((x, y + 0.475), STRUT + words)
    c.rounded_rect(x - 0.5 * w, y + 0.95, x + 0.5 * w, y + 1.12, 0.05, fill=tint("muted", 0.55), width=1.0)
    return y + 1.12


__all__ = ["COUNT", "MARK", "MINUS", "NAME", "PLUS", "STRUT", "cross", "curve", "cut", "dalton", "hook", "mass", "odd",
           "page", "planet", "row", "scale", "tag", "tint",
           "word"]
