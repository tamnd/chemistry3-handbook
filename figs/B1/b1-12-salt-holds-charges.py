"""B1, Chapter 12, fig:dna-salt. The double chain from the end in little and in much salt. The places of the ions are invented."""

import math

import numpy as np
from _b1 import DNA, page, tint
from _b1_12 import BAD, GREY, HOT, heading, panel, polar, say
from chb.figlib import FULL, figure

H, R = 3.0, 0.75


def cloud(rng, count, near, far, falls, taken):
    """Places around the chain, dense near it. falls is the length in cm over which the crowd gets thin."""
    out = []
    while len(out) < count:
        r = near + rng.exponential(falls)
        q = polar(rng.uniform(0, 360), r)
        if r < far and abs(q[1]) < 2.45 and all(math.hypot(*(q - p)) > 0.33 for p in taken):
            taken.append(q)
            out.append(q)
    return out


def ion(c, p, sign, ink, r=0.145):
    c.circle(p, r, color=ink, width=0.8, fill=tint(ink, 0.8))
    c.segment(p - (0.075, 0), p + (0.075, 0), color=ink, width=1.1)
    if sign > 0:
        c.segment(p - (0, 0.075), p + (0, 0.075), color=ink, width=1.1)


@figure("b1-12-salt-holds-charges", size=(FULL, H), kind="drawing",
        alt="Two panels. In each a blue disc, the double chain seen from its end, has ten minus signs on its rim. Left, little salt: a few small discs with plus signs stand loosely around it, far into the panel, and few with minus signs. Right, much salt: many discs with plus signs stand close to the rim, and farther out plus and minus signs are mixed.")
def f(c):
    page(c, FULL, H)
    for x, words, plus, less, falls, seed in ((3.45, "little salt", 10, 2, 1.1, 4), (10.0, "much salt", 32, 22, 0.55, 9)):
        o = np.array([x, 3.75])
        rng = np.random.default_rng(seed)
        panel(c, x - 3.1, 1.15, x + 3.1, 6.35)
        c.circle(o, R, color=DNA, width=1.4, fill=tint(DNA, 0.82))
        say(c, x, o[1], "DNA", DNA)
        for k in range(10):
            ion(c, o + polar(36 * k + 9, R), -1, DNA, 0.13)
        taken = []
        for p in cloud(rng, plus, R + 0.36, 2.9, falls, taken):
            ion(c, o + p, 1, HOT)
        for p in cloud(rng, less, R + 1.0, 2.9, 1.3, taken):
            ion(c, o + p, -1, BAD)
        heading(c, x, 6.75, words)
    for x, sign, ink, words in ((1.3, 1, HOT, "positive ion"), (4.6, -1, BAD, "negative ion"), (8.0, -1, DNA, "charge of a phosphate")):
        ion(c, np.array([x, 0.6]), sign, ink)
        say(c, x + 0.3, 0.6, words, GREY, "right")
