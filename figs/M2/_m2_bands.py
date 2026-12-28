"""Shared by the figures of M2 Chapters 7 and 8: chains of orbitals, their levels, bands and densities of states, in centimetres.

Height is energy in every drawing, so that the lowest level of a chain, alpha + 2 beta, is at the bottom. `up` is the height above alpha in units
of |beta|, and up = -2 cos(ka). The signs of a function are blue and orange, as in Q1, and a plus or a minus repeats them. A filled level is
dark, an empty one is pale. "model" under a figure says that the numbers come from an equation with chosen links.

    page(c, FULL, 3.0)
    ladder(c, 2.0, 3.0, 1.2, ring(6), electrons=6)     a column of levels, equal levels side by side
    limits(c, 0.8, 12.0, 3.0, 1.2)                      the dashed lines at alpha +- 2 beta
    beads(c, 1.0, 2.0, [1, 0, -1, 0], step=0.9)         one orbital on each atom, with its size and its sign
"""

import math

import numpy as np
from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint
from chb.figlib import physics as pl

PLUS, MINUS = "#1D4ED8", "#B45309"                     # the two signs of a function, not charges
FULLC, EMPTY = "#111827", "#6B7280"                    # filled and empty levels
BOND, ANTI = "#0F6868", "#BE123C"                      # what holds together, what pushes apart
BAND, SECOND = "#6D28D9", "#4D7C0F"                    # a band, and a second one
COPPER, ATOM = "#B45309", "#4B5563"
STRUT = r"\strut "


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def say(c, x, y, *words, step=0.42, pos="center", gap=0, **kw):
    """Some lines of words under each other. pos is the side of (x, y) on which they stand."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), STRUT + w, pos=pos, gap=gap, **kw)


def note(c, x, y, words="model", pos="left"):
    """What the numbers of a figure are. Its right end is at (x, y)."""
    c.text((x, y), STRUT + words, pos=pos, color="mutedtext", gap=0)


# ------------------------------------------------------------------------------- levels
def ring(n):
    """Heights of the levels of a ring of n equal atoms, from below."""
    return sorted(-2 * math.cos(2 * math.pi * j / n) for j in range(n))


def chain(n):
    """Heights of the levels of an open chain of n equal atoms, from below."""
    return [-2 * math.cos(j * math.pi / (n + 1)) for j in range(1, n + 1)]


def solve(n, links):
    """Heights and functions of any small set of atoms. links is a dictionary {(i, j): strength}, 1 for the usual link."""
    a = np.zeros((n, n))
    for (i, j), s in links.items():
        a[i, j] = a[j, i] = -s
    return np.linalg.eigh(a)


def for_each(levels):
    """The electron energy of one atom above alpha, with one electron from each atom, in units of |beta|. It is negative."""
    n, left, total = len(levels), len(levels), 0.0
    for v in sorted(levels):
        put = min(2, left)
        total += put * v
        left -= put
    return total / n


assert [round(-v, 3) + 0.0 for v in ring(10)] == [2, 1.618, 1.618, 0.618, 0.618, -0.618, -0.618, -1.618, -1.618, -2]
assert [round(-for_each(ring(n)), 3) for n in (4, 6, 10)] == [1.0, 1.333, 1.294] and round(4 / math.pi, 3) == 1.273
for _n in range(3, 40):
    _links = {(i, (i + 1) % _n): 1 for i in range(_n)}
    assert np.allclose(solve(_n, _links)[0], ring(_n))
    del _links[(_n - 1, 0)]
    assert np.allclose(solve(_n, _links)[0], chain(_n))


def groups(levels):
    out = []
    for v in sorted(levels):
        if out and abs(out[-1][0] - v) < 1e-7:
            out[-1].append(v)
        else:
            out.append([v])
    return out


def ladder(c, x0, y0, scale, levels, electrons=0, w=0.55, gap=0.14, width=2.0, arrows=False, thin=False):
    """A column of levels with its middle at x0 and alpha at the height y0; scale is the centimetres for one |beta|. Equal levels stand side by
    side. The first electrons fill from below, two in each. thin draws each level over the whole width, for many atoms."""
    left = electrons
    for g in groups(levels):
        n, y = len(g), y0 + scale * g[0]
        here = min(left, 2 * n)
        left -= here
        if thin:
            c.segment((x0 - w / 2, y), (x0 + w / 2, y), color=FULLC if here else EMPTY, width=width, layer=MAIN)
            continue
        total = n * w + (n - 1) * gap
        for i in range(n):
            a = x0 - total / 2 + i * (w + gap)
            mine = here / n
            c.segment((a, y), (a + w, y), color=FULLC if mine else EMPTY, width=width if mine or not electrons else 0.6 * width, layer=MAIN)
            if arrows and mine:
                spins = (0.36, 0.64) if mine == 2 else (0.5,)
                for k, s in enumerate(spins):
                    d = 0.17 * (1 if k == 0 else -1)
                    c.path([(a + s * w, y - d), (a + s * w, y + d)], color=FULLC, width=1.0, arrow="->", layer=MARK)


def limits(c, x0, x1, y0, scale, names="left", middle=True, gap=3):
    """The dashed lines at the two ends of a band and, with middle, at alpha."""
    for v, name in ((-2, r"\alpha + 2\beta"), (0, r"\alpha"), (2, r"\alpha - 2\beta")):
        if v == 0 and not middle:
            continue
        c.segment((x0, y0 + scale * v), (x1, y0 + scale * v), color="muted", width=0.7, dash="dashed", layer=BACK)
        if names:
            c.label((x0 if names == "left" else x1, y0 + scale * v), name, pos=names, gap=gap)


def energy_arrow(c, x, y0, y1, words="energy"):
    """The axis of energy, with its word turned along it."""
    c.path([(x, y0), (x, y1)], color="ink", width=0.9, arrow="->")
    c.text((x, y1), words, pos="above", gap=2)


# ------------------------------------------------------------------------------- orbitals on a chain
def lobe(c, x, y, v, r=0.36, signs=True):
    """One s orbital: its radius grows with the size of v, and its colour and its sign are those of v."""
    if abs(v) < 0.05:
        return
    ink = PLUS if v > 0 else MINUS
    c.circle((x, y), r * abs(v), color=ink, width=0.8, fill=tint(ink, 0.62), layer=FILL)
    if signs and r * abs(v) > 0.13:
        c.label((x, y), "+" if v > 0 else "{-}", pos="center", size="footnotesize", tick=True)


def beads(c, x0, y, values, step=0.9, r=0.36, line=True, signs=True, dots=True):
    """A chain of s orbitals, the first atom at (x0, y)."""
    if line:
        c.segment((x0, y), (x0 + step * (len(values) - 1), y), color="muted", width=0.9, layer=BACK)
    for i, v in enumerate(values):
        lobe(c, x0 + i * step, y, v, r, signs)
        if dots and abs(v) < 0.05:
            c.circle((x0 + i * step, y), 0.055, color=None, fill=ATOM, layer=MARK)


def dumbbell(c, x, y, v=1.0, h=0.4, w=0.2):
    """One p orbital that points along the chain. v = 1 has the plus at the right."""
    t = np.linspace(0, 2 * math.pi, 40)
    for side in (1, -1):
        ink = PLUS if side * v > 0 else MINUS
        body = [(x + side * h * abs(v) * (1 - math.cos(a)) / 2, y + w * abs(v) * math.sin(a) * math.sin(a / 2)) for a in t]
        c.polygon(body, color=ink, width=0.8, fill=tint(ink, 0.6), layer=FILL)
        c.label((x + 0.6 * side * h * abs(v), y), "+" if side * v > 0 else "{-}", pos="center", size="footnotesize", tick=True)


def atoms(c, x0, y, n, step=0.9, r=0.2, color=COPPER, links=()):
    """A row of balls. links gives the lengths of the steps, one after the other, in place of equal ones."""
    x, out = x0, []
    for i in range(n):
        out.append(x)
        x += links[i % len(links)] if links else step
    c.segment((out[0], y), (out[-1], y), color="muted", width=0.9, layer=BACK)
    for p in out:
        c.circle((p, y), r, color=color, width=0.8, fill=tint(color, 0.55), layer=FILL)
    return out


# ------------------------------------------------------------------------------- bands
def band(t, up=0.0, link=1.0):
    """The height of a band of s orbitals at ka = t."""
    return up - 2 * link * np.cos(t)


def pair_band(t, one, two):
    """Height of the upper of the two bands of a chain with the links one and two; the lower one has the other sign. t = k times the long step."""
    return np.sqrt(one * one + two * two + 2 * one * two * np.cos(t))


def crowd(x):
    """Density of states of a chain, in units of its value in the middle, at the height x between -2 and 2."""
    return 2 / np.sqrt(4 - np.asarray(x) ** 2)


assert round(float(crowd(1.9)), 1) == 3.2


def k_frame(c, box, up=(-2.6, 2.6), ticks=True, y="", top=1.0):
    """A frame with k from 0 to pi/a and the energy from alpha + 2 beta to alpha - 2 beta."""
    f = pl.Frame(c, (0, top * math.pi), up, box=box)
    x0, y0, x1, y1 = box
    c.path([(x0, y0), (x1 + 0.35, y0)], color="ink", width=0.9, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.2)], color="ink", width=0.9, arrow="->")
    c.label((x1 + 0.35, y0), "k", pos="right", gap=3)
    if ticks:
        for v, name in ((0, "0"), (math.pi / 2, r"\pi/2a"), (math.pi, r"\pi/a")):
            p = f(v, up[0])
            c.segment(p, (p[0], p[1] - 0.1), color="ink", width=0.8)
            c.label((p[0], p[1] - 0.1), name, pos="below", gap=2, size="footnotesize")
    if y:
        c.text((x0, y1 + 0.2), y, pos="above", gap=3)
    return f


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=BACK)


__all__ = [
    "ANTI", "ATOM", "BACK", "BAND", "BOND", "COPPER", "EMPTY", "FILL", "FULL", "FULLC", "MAIN", "MARK", "MINUS", "PLUS", "SECOND", "STRUT",
    "atoms", "band", "beads", "card", "chain", "crowd", "dumbbell", "energy_arrow", "figure", "for_each", "groups", "k_frame", "ladder", "limits",
    "lobe", "math", "note", "np", "page", "pair_band", "pl", "ring", "say", "solve", "tint",
]  # fmt: skip
