"""Shared by the figures of F4, Chapter 1: cards with a name, a heap of powder, cups, boxes for ions, and the numbers of
the three sodas. All sizes are in centimetres."""

from math import cos, pi, sin

from _f4_tags import COUNT, MARK, MINUS, PLUS, STRUT, page, tint

from chb.figlib import elements as el

# standard atomic weights as the book uses them, g/mol
H, C, O, NA = 1.008, 12.011, 15.999, 22.990
BAKING, WASHING, WATER, GAS = NA + H + C + 3 * O, 2 * NA + C + 3 * O, 2 * H + O, C + 2 * O
CRYSTALS = WASHING + 10 * WATER
SODAS = {"baking soda": (BAKING, 1), "washing soda": (WASHING, 2), "its crystals": (CRYSTALS, 2)}


def sodium(name, mass):
    """The mass of sodium in this mass of a soda, in g."""
    m, n = SODAS[name]
    return mass / m * n * NA


def gas(name, mass):
    """The mass of carbon dioxide from this mass of a soda with enough acid, in g: one molecule for each carbon."""
    return mass / SODAS[name][0] * GAS


def card(c, x, y, words, w, note="", colour=None, h=0.6, math=False):
    """A card with its middle at (x, y) and a grey note under it."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, width=0.8, fill=tint(colour, 0.86) if colour else "white",
                   color=colour or "muted")
    c.label((x, y), words if math else STRUT + words, pos="center", math=math)
    if note:
        c.text((x, y - h / 2 - 0.24), STRUT + note, color="mutedtext")


def heap(c, x, y, w, h, colour="#F4F2EC", grains=9):
    """A heap of powder on the line y, with its middle at x."""
    pts = [(x - w / 2 + w * k / 40, y + h * (sin(pi * k / 40) ** 1.35 + 0.03 * sin(5 * pi * k / 40))) for k in range(41)]
    c.curve(pts, color="muted", width=0.9, fill=colour, closed=True)
    for k in range(grains):
        u = -0.32 + 0.64 * k / (grains - 1)
        v = (0.18 + 0.2 * ((k * 5) % 3)) * (1 - 1.9 * abs(u))
        c.circle((x + u * w, y + v * h + 0.04), 0.025, n=10, fill="muted", color="muted", width=0.2)


def cup(c, x, y, w, h, level=0.45, foam=0.0):
    """An open glass with its floor at y. level is the share that liquid fills, foam the height of the foam in cm."""
    r = w / 2
    top = y + level * h
    c.polygon([(x - r, y), (x + r, y), (x + r, top), (x - r, top)], fill=tint("#1D4ED8", 0.86), color=None)
    if foam:
        c.polygon([(x - r, top), (x + r, top), (x + r, top + foam), (x - r, top + foam)], fill="#F4F2EC", color=None)
        n = max(3, round(w / 0.3))
        for j in range(max(1, round(foam / 0.24))):
            for i in range(n):
                q = 0.08 + 0.022 * ((3 * i + 2 * j) % 3)
                c.circle((x - r + 0.06 + (i + 0.5 + 0.2 * (j % 2 - 0.5)) * (w - 0.12) / n, top + 0.12 + 0.24 * j), q, n=24, fill="white", color="muted", width=0.5)
    c.path([(x - r, y + h), (x - r, y), (x + r, y), (x + r, y + h)], width=1.2)


def carbonate(c, x, y, r=0.5, hydrogen=False):
    """The carbonate ion as touching balls, or with hydrogen=True the hydrogencarbonate ion. r is the ball of an oxygen."""
    s = r / 0.5
    if hydrogen:
        el.atom(c, (x + 1.06 * s, y + 0.61 * s), "H", r=0.27 * s, show="mark")
    for dx, dy in ((0.6, 0.35), (-0.6, 0.35), (0, -0.7)):
        el.atom(c, (x + dx * s, y + dy * s), "O", r=r, show="mark")
    el.atom(c, (x, y), "C", r=0.38 * s, show="mark")


def burst(c, x, y, r, colour=MINUS):
    """A star that marks harm."""
    pts = [((r if k % 2 else 0.45 * r) * cos(pi * k / 8) + x, (r if k % 2 else 0.45 * r) * sin(pi * k / 8) + y) for k in range(16)]
    c.polygon(pts, fill=tint(colour, 0.7), color=colour, width=0.8)


__all__ = ["BAKING", "COUNT", "CRYSTALS", "GAS", "MARK", "MINUS", "NA", "PLUS", "SODAS", "STRUT", "WASHING", "WATER", "burst", "carbonate", "card", "cup",
           "gas", "heap", "page", "sodium", "tint"]
