"""Shared by the figures of S13, Chapter 3: a nucleus as one ball with its plus, an atom with its rings, a card with rows,
and the isotopes that nature has for the elements 1 to 20."""

import math

from _s13 import ELECTRON, NEUTRON, PROTON, electron, neutron, proton, shells

from chb.figlib import tint

SYMBOLS = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca".split()
NAMES = ("hydrogen helium lithium beryllium boron carbon nitrogen oxygen fluorine neon sodium magnesium aluminium silicon phosphorus "
         "sulfur chlorine argon potassium calcium").split()
# The mass numbers that nature has for each Z, IAEA Live Chart of Nuclides, read as single values on 2026-12-23. SLOW decay slowly.
IN_NATURE = {1: (1, 2), 2: (3, 4), 3: (6, 7), 4: (9,), 5: (10, 11), 6: (12, 13), 7: (14, 15), 8: (16, 17, 18), 9: (19,), 10: (20, 21, 22),
             11: (23,), 12: (24, 25, 26), 13: (27,), 14: (28, 29, 30), 15: (31,), 16: (32, 33, 34, 36), 17: (35, 37), 18: (36, 38, 40),
             19: (39, 40, 41), 20: (40, 42, 43, 44, 46, 48)}
SLOW = {(19, 40), (20, 48)}
assert sum(map(len, IN_NATURE.values())) == 47
STABLE = [(z, a - z) for z, every in IN_NATURE.items() for a in every if (z, a) not in SLOW]
assert len(STABLE) == 45 and sum(z == n for z, n in STABLE) == 13


def core(c, x, y, z, r=0.36, size="footnotesize"):
    """A nucleus as one ball with the number of its plus in it."""
    c.circle((x, y), r, fill=PROTON, color=PROTON, width=0.5)
    c.label((x, y), f"{z}+", pos="center", color="white", size=size)


def atom(c, x, y, z, counts, first=0.62, step=0.4, r=0.09, nucleus=0.33, size="footnotesize"):
    """An atom or an ion: the plus in the middle and the rings of the count. Gives the radius of the last ring."""
    out = shells(c, x, y, counts, first, step, r)
    core(c, x, y, z, nucleus, size)
    return out


def ball(c, kind, x, y, r=0.15):
    {"p": proton, "n": neutron, "e": electron}[kind](c, x, y, r)


def row(c, kind, n, x, y, step=0.38, r=0.15):
    """n balls of one kind in a row, the first one with its middle at (x, y)."""
    for k in range(n):
        ball(c, kind, x + k * step, y, r)


def card(c, x, y, w, h, title, lines, colour=NEUTRON, size="footnotesize", split=0.62):
    """A card with its lower left corner at (x, y), a title and rows of a name and a number. A number that is lost, such as (a), has a frame."""
    c.rounded_rect(x, y, x + w, y + h, 0.12, color=colour, width=0.9, fill="white")
    c.path([(x + 0.05, y + h - 0.62), (x + w - 0.05, y + h - 0.62)], color=colour, width=0.6)
    c.text((x + w / 2, y + h - 0.32), rf"\textbf{{{title}}}", pos="center")
    dy = (h - 0.62) / len(lines)
    for k, (name, value) in enumerate(lines):
        v = y + h - 0.62 - (k + 0.5) * dy
        c.text((x + 0.15, v), name, pos="right", gap=0, size=size)
        if value.startswith("("):
            c.rounded_rect(x + w * split + 0.1, v - 0.2, x + w - 0.15, v + 0.2, 0.06, color="#B45309", width=0.7, fill=tint("#B45309", 0.88))
        c.text((x + w * split + 0.25, v), value, pos="right", gap=0, size=size)


def cloud(c, x, y, r, dark=0.86):
    c.circle((x, y), r, fill=tint(ELECTRON, dark), color=tint(ELECTRON, 0.45), width=0.6)


def spread(n, x, y, r0, r1, turn=0.0):
    """n places in a ring-shaped room between r0 and r1, spread evenly and always in the same way."""
    out = []
    for k in range(n):
        q = math.sqrt(r0 * r0 + (r1 * r1 - r0 * r0) * (k + 0.5) / n)
        a = turn + k * 2.399963
        out.append((x + q * math.cos(a), y + q * math.sin(a)))
    return out


__all__ = ["IN_NATURE", "NAMES", "SLOW", "STABLE", "SYMBOLS", "atom", "ball", "card", "cloud", "core", "row", "spread"]
