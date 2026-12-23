"""Shared by the figures of E1, Chapter 5: cups, tea bags, bars with words, and the brown molecule of tea.

Coffee is dark brown and tea is red-brown. Caffeine is violet and has a C or its name. The skin on tea is a brown line
with cracks. Lengths are centimetres on the page.
"""

import math
import random

from _e1 import page, polar, tint
from _e1_ideas import STRUT

from chb.figlib import BACK, FILL, MARK

COFFEE, MILD, CREMA = "#5B3A1E", "#7A5230", "#C58F4E"
TEA, HARD, PALE, WATER = "#C2601C", "#7C3F16", "#E9A645", "#DCEAF5"
CAFFEINE, BROWN, CALCIUM, HYDRO, OXYGEN = "#6D28D9", "#92400E", "#86198F", "#1D4ED8", "#BE123C"
GREY, TEAL, BLUE, AMBER, GREEN = "#6B7280", "#0F6868", "#1D4ED8", "#B45309", "#15803D"
LEMON = "#F5DB4A"


def say(c, x, y, words, colour="ink", pos="center", size=None):
    c.text((x, y), STRUT + words, pos=pos, color=colour, gap=0, **({"size": size} if size else {}))


def lines(c, x, y, words, step=0.42, colour="ink", pos="center"):
    """Lines of words, the first one at the height y."""
    for k, t in enumerate(words):
        say(c, x, y - step * k, t, colour, pos)


def quad(c, x0, y0, x1, y1, fill=None, colour=None, width=0.8, layer=FILL):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer)


def mug(c, x, y, w=1.6, h=1.5, level=0.8, fill=COFFEE, handle=True, clear=False):
    """A cup with the middle of its floor at (x, y), with the drink in section. Gives the height of the surface."""
    def half(t):
        return 0.5 * w * (0.84 + 0.16 * t)
    if handle:
        c.path([(x + half(0.75) - 0.02, y + 0.78 * h), (x + half(1) + 0.3, y + 0.76 * h), (x + half(1) + 0.34, y + 0.42 * h), (x + half(0.25), y + 0.26 * h)],
               color="ink", width=1.6)
    if level:
        c.path([(x - half(0), y), (x + half(0), y), (x + half(level), y + level * h), (x - half(level), y + level * h)], closed=True, color=None, fill=fill, layer=FILL)
    c.path([(x - half(1), y + h), (x - half(0), y), (x + half(0), y), (x + half(1), y + h)], color="muted" if clear else "ink", width=1.4)
    return y + level * h


def skin(c, x0, x1, y, cracks=4, seed=1, colour=BROWN, width=2.2):
    """A skin on a surface, seen from the side: plates with gaps between them."""
    dice = random.Random(seed)
    at = [x0] + sorted(x0 + (x1 - x0) * (k + 0.3 + 0.4 * dice.random()) / (cracks + 1) for k in range(cracks + 1))[:cracks] + [x1]
    for a, b in zip(at, at[1:], strict=False):
        c.segment((a + 0.035, y + 0.03), (b - 0.035, y + 0.03 + 0.03 * dice.uniform(-1, 1)), color=colour, width=width, layer=MARK)


def bag(c, x, y, s=1.0, thread=1.0):
    """A tea bag with the middle of its lower edge at (x, y), with leaf in it and a thread that goes up."""
    c.path([(x - 0.3 * s, y), (x + 0.3 * s, y), (x + 0.3 * s, y + 0.62 * s), (x + 0.12 * s, y + 0.8 * s), (x - 0.12 * s, y + 0.8 * s), (x - 0.3 * s, y + 0.62 * s)],
           closed=True, color="ink", width=0.7, fill="#F3EADB")
    quad(c, x - 0.24 * s, y + 0.06 * s, x + 0.24 * s, y + 0.45 * s, fill="#4A3320", layer=MARK)
    c.segment((x, y + 0.8 * s), (x, y + 0.8 * s + thread), color="muted", width=0.7)


def lemon(c, p, r=0.36):
    """A slice of lemon."""
    c.circle(p, r, color="#C9A40C", width=1.2, fill="#FBF3B8")
    c.circle(p, 0.8 * r, color=None, fill=LEMON)
    for a in range(0, 180, 45):
        c.segment(polar(p, a, 0.8 * r), polar(p, a + 180, 0.8 * r), color="#FBF3B8", width=0.9)


def rings(c, p, r=0.16, turn=0.0, colour=BROWN):
    """A brown molecule of tea: three rings in a row with OH arms, as a sign and not as a formula."""
    u = (math.cos(math.radians(turn)), math.sin(math.radians(turn)))
    for k in (-1, 0, 1):
        q = (p[0] + 1.73 * r * k * u[0], p[1] + 1.73 * r * k * u[1])
        c.path([polar(q, turn + 30 + 60 * i, r) for i in range(6)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.6), layer=FILL)
    for k, a in ((-1, 180), (-1, 120), (1, 0), (1, 60), (0, -90)):
        q = (p[0] + 1.73 * r * k * u[0], p[1] + 1.73 * r * k * u[1])
        c.segment(polar(q, turn + a, 0.9 * r), polar(q, turn + a, 1.6 * r), color=colour, width=0.9)
        c.circle(polar(q, turn + a, 1.6 * r), 0.32 * r, color=colour, width=0.4, fill=colour)


def sketch(c, mol, at, bond=1.0, colour=CAFFEINE, width=1.2):
    """The skeletal formula of a record in a panel of any scale, with its middle at `at`. Corners are carbon atoms."""
    x, y = zip(*mol.xy, strict=True)
    mid = (0.5 * (min(x) + max(x)), 0.5 * (min(y) + max(y)))
    q = [(at[0] + bond * (a - mid[0]), at[1] + bond * (b - mid[1])) for a, b in mol.xy]
    for b in mol.bonds:
        (x0, y0), (x1, y1) = q[b.a], q[b.b]
        s = [0.27 if mol.atoms[k].symbol != "C" else 0.0 for k in (b.a, b.b)]
        dx, dy = x1 - x0, y1 - y0
        p, r = (x0 + s[0] * dx, y0 + s[0] * dy), (x1 - s[1] * dx, y1 - s[1] * dy)
        if b.order == 1:
            c.segment(p, r, color=colour, width=width)
        for k in (-1, 1) if b.order == 2 else ():
            c.segment((p[0] - 0.07 * k * dy, p[1] + 0.07 * k * dx), (r[0] - 0.07 * k * dy, r[1] + 0.07 * k * dx), color=colour, width=width)
    for p, a in zip(q, mol.atoms, strict=True):
        if a.symbol != "C":
            c.label(p, rf"\mathrm{{{a.symbol}}}", pos="center", color=colour, size="footnotesize")


def ball(c, p, words, r=0.22, colour=GREY):
    """A small ball with letters."""
    c.circle(p, r, color=colour, width=0.8, fill=tint(colour, 0.78))
    c.label(p, words, pos="center", size="footnotesize", tick=True)


def bars(c, items, x0, top, k, step=0.62, high=0.4, unit="", pale=0.45, digits=None):
    """Lying bars from x0, the first with its middle at `top`. items are (name, value, colour, words after the bar)."""
    for i, (name, v, colour, after) in enumerate(items):
        y = top - step * i
        say(c, x0 - 0.15, y, name, pos="left")
        quad(c, x0, y - high / 2, x0 + k * v, y + high / 2, fill=tint(colour, pale), colour=colour)
        say(c, x0 + k * v + 0.15, y, after or f"{v}{unit}", pos="right")


def left(t, cups, half):
    """Milligrams at the hour t of cups (hour, milligrams), each of which is halved in `half` hours."""
    return sum(m * 0.5 ** ((t - h) / half) for h, m in cups if h <= t)


def day(cups, half, t0, t1, step=0.05):
    """The points (hour, milligrams) of a day, with an upright step at each cup."""
    out = []
    for k in range(round((t1 - t0) / step) + 1):
        t = t0 + step * k
        for h, _ in cups:
            if t - step < h - 1e-9 <= t:
                out += [(h, left(h - 1e-9, cups, half)), (h, left(h, cups, half))]
        out.append((t, left(t + 1e-9, cups, half)))
    return sorted(out, key=lambda q: q[0])


def ruler(c, x0, k, ticks, y0, y1, words=""):
    """Upright lines of a scale from y0 to y1, with their numbers below, and the unit after the last one."""
    for t in ticks:
        c.segment((x0 + k * t, y0), (x0 + k * t, y1), color="light", width=0.6, layer=BACK)
        c.text((x0 + k * t, y0 - 0.25), f"{t:g}", size="footnotesize")
    if words:
        say(c, x0 + k * ticks[-1] + 0.35, y0 - 0.25, words, "mutedtext", "right")


__all__ = ["AMBER", "BLUE", "BROWN", "CAFFEINE", "CALCIUM", "COFFEE", "CREMA", "GREEN", "GREY", "HARD", "HYDRO", "LEMON", "MILD", "OXYGEN", "PALE", "STRUT", "TEA", "TEAL",
           "WATER", "bag", "ball", "bars", "day", "left", "lemon", "lines", "mug", "page", "polar", "quad", "rings", "ruler", "say", "sketch", "skin", "tint"]
