"""Shared by the figures of Chapter 8 of O2, "Conjugate Addition": the two poor carbon atoms of an enone with their marks, the thiolate of the
records, the four constants of the chapter and the two dozen reactions as small drawings for the big sheet (_o2_sheet.py).

    door(c, at(4), "near")                       # a ring round the C=O carbon, in the colour of the near door
    door(c, at(2), "far")
"""

import math

import numpy as np
from _o2 import CENTRE, IN, OUT, RIGHT, WRONG, backward, both, bent, cross, hook, move, page, tint, word
from _o2_01 import band, say
from _o2_03 import general, step
from _o2_07 import ET, ETS, GIVE, TAKE, axis, chain, cutline, fields, panel, piece, scene, smooth

from chb.figlib import FULL, figure

NEAR, FAR = OUT, IN                                      # the near door is orange, the far door is blue
COLOUR = {"near": NEAR, "far": FAR}
CONSTANTS = (1.0, 0.10, 0.10, 0.0002)                    # near, back from near, far, back from far; invented for the chapter
WIDE = 2.54 * FULL


def door(c, p, which, r=0.24, words=None, side=(0, -1), gap=0.42):
    """A ring round a poor carbon atom, with the word near or far beside it. words = "" leaves the word out."""
    colour, text = COLOUR[which], which if words is None else words
    c.circle(tuple(p), r, color=colour, width=1.5, dash="solid" if which == "near" else "dashed")
    if text:
        say(c, p[0] + gap * side[0], p[1] + gap * side[1], text, colour, "right" if side[0] > 0.5 else "left" if side[0] < -0.5 else "center")


def shares(k, t):
    """The shares of enone, near and far product at the time t, from an enone with nothing else. k are the four constants."""
    kn, bn, kf, bf = k
    m = np.array([[-(kn + kf), bn, bf], [kn, -bn, 0.0], [kf, 0.0, -bf]])
    w, v = np.linalg.eig(m)
    return np.real(v @ (np.exp(w * t) * np.linalg.solve(v, np.array([1.0, 0.0, 0.0]))))


def curves(c, box, k, lo=-1, hi=3.5, words=(), ticks=(0.1, 1, 10, 100, 1000), n=160, title="", low=True):
    """The near product (orange, full line) and the far product (blue, dashed) against the logarithm of time. words are (text, colour, x, y) in the
    units of the graph. Gives the function from (logarithm of time, share) to the page."""
    x0, y0, x1, y1 = box

    def at(u, s):
        return x0 + (x1 - x0) * (u - lo) / (hi - lo), y0 + (y1 - y0) * s
    c.path([(x0, y1 + 0.15), (x0, y0), (x1, y0)], color="ink", width=0.7)
    for t in ticks:
        p = at(math.log10(t), 0)
        c.segment(p, (p[0], p[1] - 0.1), color="ink", width=0.6)
        if low:
            say(c, p[0], p[1] - 0.33, f"{t:g}", "mutedtext")
    for s in (0, 0.5, 1):
        p = at(lo, s)
        c.segment(p, (p[0] - 0.1, p[1]), color="ink", width=0.6)
        say(c, p[0] - 0.16, p[1], f"{100 * s:.0f}", "mutedtext", "left")
    u = np.linspace(lo, hi, n)
    s = np.array([shares(k, 10 ** x) for x in u])
    c.path([at(x, y) for x, y in zip(u, s[:, 1], strict=True)], color=NEAR, width=1.8)
    c.path([at(x, y) for x, y in zip(u, s[:, 2], strict=True)], color=FAR, width=1.8, dash="dashed")
    for text, colour, a, b in words:
        say(c, *at(a, b), text, colour)
    if title:
        say(c, (x0 + x1) / 2, y1 + 0.3, title)
    return at


def go(c, p, q, colour="ink", width=1.1, dash=None):
    c.path([p, q], color=colour, width=width, arrow="->", **({"dash": dash} if dash else {}))


__all__ = ["CENTRE", "COLOUR", "CONSTANTS", "ET", "ETS", "FAR", "FULL", "GIVE", "IN", "NEAR", "OUT", "RIGHT", "TAKE", "WIDE", "WRONG", "axis", "backward", "band", "bent", "both", "chain",
           "cross", "curves", "cutline", "door", "fields", "figure", "general", "go", "hook", "math", "move", "np", "page", "panel", "piece", "say", "scene", "shares", "smooth", "step", "tint", "word"]
