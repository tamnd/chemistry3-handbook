"""B1, Chapter 10, fig:swe-three-views. Starch as a powder that goes blue, as a coil, and as one unit in brackets."""

import numpy as np
from _b1 import page
from _b1_10 import (
    ALPHA,
    GREY,
    IODINE,
    Flat,
    chain_in_space,
    group,
    ruler,
    say,
    sticks,
    tie,
    view,
)
from chb.figlib import FULL, figure

COLOURS = "real"
H, S = 2.7, 0.2                                            # S: cm for each Å, 20 million times larger


def heap(c, x, y, wide, high, rng):
    """A heap of white powder with loose grains at its foot."""
    t = np.linspace(-1, 1, 41)
    edge = high * np.exp(-3.2 * t ** 2) + rng.uniform(-0.02, 0.03, 41)
    edge[[0, -1]] = 0
    c.polygon([*zip(x + wide * t, y + edge, strict=True)], color="#B9B9B2", width=0.9, fill="#FDFDFB")
    for k in range(26):
        q = x + wide * rng.uniform(-1.0, 1.0)
        c.circle((q, y - rng.uniform(0.0, 0.16)), rng.uniform(0.02, 0.045), color="#B9B9B2", width=0.4, fill="white")


@figure("b1-10-three-views-starch", size=(FULL, H), kind="three-views",
        alt="Three panels. Left, for the eye: a heap of white powder, and below it the same heap with a dark blue top where iodine fell. Middle, the molecule: a coil of twelve glucose units as sticks, two turns long, with a ruler of 1 nanometre. Right, the formula: one flat ring of glucose in brackets with the letter n, and an oxygen atom in brown that leads out of the brackets to the next unit.")
def f(c):
    page(c, FULL, H)
    for x, name in ((2.0, "the eye"), (6.4, "the molecule"), (10.95, "the formula")):
        say(c, x, 6.45, name)
    for x in (4.05, 8.6):
        c.segment((x, 0.35), (x, 6.2), color="light", width=0.8)
    rng = np.random.default_rng(7)
    heap(c, 2.0, 4.1, 1.45, 1.3, rng)
    say(c, 2.0, 3.55, "a white powder", GREY)
    heap(c, 2.0, 1.2, 1.45, 1.3, rng)
    t = np.linspace(-0.42, 0.42, 21)
    top = 1.2 + 1.3 * np.exp(-3.2 * t ** 2) + 0.03
    low = 1.75 + 0.12 * np.cos(np.linspace(0, 5 * np.pi, 21)) + 0.6 * np.abs(t)
    c.polygon([*zip(2.0 + 1.45 * t, top, strict=True), *reversed([*zip(2.0 + 1.45 * t, np.minimum(low, top), strict=True)])], color=None, fill=IODINE)
    say(c, 2.0, 0.6, "with iodine", IODINE)
    sticks(c, chain_in_space("alpha", 12), view(S, (6.35, 3.6), 90), r=0.055, width=1.1, link=ALPHA)
    ruler(c, 5.4, 0.7, S, 10, "1 nm")
    ring = Flat(c, 10.95, 3.6, form="a", size=0.95, leave=((1, "down"), (4, "down")))
    y = 2.05
    p, q = np.array([ring[4][0], y]), np.array([ring[1][0], y])
    c.path([ring[4], p, (9.0, y)], color=ALPHA, width=1.4)
    o = q + (0.0, -0.02)
    group(c, o, "O", colour=ALPHA)
    tie(c, ring[1], o, ALPHA, 1.4)
    tie(c, (12.9, y), o, ALPHA, 1.4)
    for x, s in ((9.3, 1), (12.55, -1)):
        c.path([(x + 0.18 * s, 5.3), (x, 5.3), (x, 1.55), (x + 0.18 * s, 1.55)], color="ink", width=1.2)
    say(c, 12.75, 1.5, "$n$")
    say(c, 10.95, 0.7, "the same unit, $n$ times", GREY)
