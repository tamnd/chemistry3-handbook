"""The numbers of M2 Chapter 9 and a frame for its graphs.

    share(1000, 0)                       the share of empty sodium places, 4.6e-06, from the enthalpy of the pair alone
    share(1000)                          the same with the entropy that comes from the neighbours, 1.0e-04
    with_dirt(share(800), 1e-6)          the share when one sodium in a million is replaced by an ion with two charges
    at = plot(c, 1.6, 1.0, 9, 4, (0, 10), (0, 1), [0, 5, 10], [0, 1], "x", "y")      a frame, and a function from numbers to places

The values for the pair are those of Dreyfus and Nowick 1962: 2.12 eV for the pair, 0.80 eV for a jump, 6.2 k for the entropy.
"""

import math

from _m2_defects import *

KB = 8.617333e-5                                       # eV/K
R, EV = 8.314463, 96.48533                             # J/(mol K), kJ/mol for one eV
PAIR, JUMP, SHAKE = 2.12, 0.80, 6.2                    # eV, eV, in units of k
ROSE, TEAL, BLUE, AMBER, INK2 = "#BE123C", "#0F6868", "#1E6091", "#B45309", "#374151"


def share(t, shake=SHAKE):
    return math.exp(shake / 2 - PAIR / (2 * KB * t))


def with_dirt(own, dirt):
    """Empty sodium places when own is their share in a pure crystal and dirt that of the ions with two charges."""
    return dirt / 2 + math.sqrt(dirt * dirt / 4 + own * own)


def cost(x):
    """Enthalpy of a share x of empty places, in J for one mole of salt."""
    return x * PAIR * EV * 1000


def gain(x, t):
    """T times the entropy of mixing on both kinds of places, in J for one mole of salt."""
    return 0.0 if x <= 0 else -2 * R * t * (x * math.log(x) + (1 - x) * math.log(1 - x))


def current(t, dirt):
    """The conductivity of salt times the temperature, against that of a pure crystal at 1000 K: the share of empty places times the chance of a jump."""
    return with_dirt(share(t), dirt) / share(1000) * math.exp(-JUMP / KB * (1 / t - 1 / 1000))


def density(cell, plus, minus, x, foreign, model):
    """Density in g/cm3 of a salt of the NaCl type with the edge cell in pm when a share x of the positive ions is a foreign ion with two charges:
    model "empty" leaves one place empty for each of them, model "between" puts one more negative ion between the places."""
    m = plus + minus + x * (foreign - 2 * plus if model == "empty" else foreign - plus + minus)
    return 4 * m / 6.02214076e23 / (cell * 1e-10) ** 3


def plot(c, x, y, w, h, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=True, xwords=None, ywords=None, below=0.78):
    """The frame of a graph with its lower left corner at (x, y). Gives a function from numbers to places."""
    def at(a, b):
        return x + w * (a - xs[0]) / (xs[1] - xs[0]), y + h * (b - ys[0]) / (ys[1] - ys[0])
    for k, b in enumerate(yticks):
        p = at(xs[0], b)
        if grid and abs(p[1] - y) > 1e-6:
            c.segment(p, (x + w, p[1]), color="#E2E5E9", width=0.6)
        c.segment(p, (p[0] - 0.1, p[1]), color=EDGE, width=0.8)
        words(c, p[0] - 0.12, p[1], (ywords or [f"{b:g}" for b in yticks])[k], "left", gap=1)
    for k, a in enumerate(xticks):
        p = at(a, ys[0])
        c.segment((p[0], y), (p[0], y - 0.1), color=EDGE, width=0.8)
        words(c, p[0], y - 0.12, (xwords or [f"{a:g}" for a in xticks])[k], "below", gap=1)
    c.path([(x, y + h), (x, y), (x + w, y)], color=EDGE, width=1.0)
    if xlabel:
        words(c, x + w, y - below, xlabel, "left")
    if ylabel:
        words(c, x - 0.1, y + h + 0.32, ylabel, "right")
    return at


def tens(k):
    """A power of ten for an axis."""
    return "1" if k == 0 else f"$10^{{{k}}}$"


def curve(c, at, f, a, b, colour, width=2.0, n=80, dash=None):
    """The graph of f from a to b."""
    c.path([at(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)], color=colour, width=width, **({"dash": dash} if dash else {}))


def salt_cube(c, x, y, s, ink, fill=0.72):
    """A clear cube of salt with its lower left front corner at (x, y) and the edge s, in a colour."""
    d = 0.38 * s
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint(ink, fill), color=ink, width=1.3)
    c.polygon([(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], fill=tint(ink, fill + 0.14), color=ink, width=1.3)
    c.polygon([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], fill=tint(ink, fill - 0.14), color=ink, width=1.3)


def electron(c, x, y, r=0.16):
    """An electron: a small dark ball with its sign."""
    c.circle((x, y), r, fill="#111827", color="#111827", width=0.8)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color="white", width=1.4)


__all__ = ["AMBER", "BLUE", "EDGE", "EV", "FULL", "GREY", "INK2", "IONS", "JUMP", "KB", "NEG", "OTHER", "OTHERNEG", "PAIR", "POS", "R", "RIGHT", "ROSE", "SHAKE", "TEAL", "WRONG",
           "arrow", "cost", "cross", "current", "curve", "density", "electron", "empty", "figure", "gain", "hook", "ion", "layer", "lines", "math", "note", "page", "plot", "salt_cube", "share", "table", "tens", "tint", "with_dirt", "words"]
