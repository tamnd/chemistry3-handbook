"""E1, Chapter 7, fig:bak-foam-of-egg-white. Folded protein, open chains, and chains in the skin of a bubble, as a scheme."""

import math

from _e1_07 import page

from chb.figlib import BACK, FILL, FULL, figure, tint

H = 2.35
PROTEIN, AIRY, WATER = "#1D4ED8", "#B45309", "#0284C7"               # the part of a chain that likes water, the part that avoids it


def strand(c, f, n=120, parts=5):
    """A chain along f(0 to 1), with parts of two colours in turn."""
    for k in range(parts):
        c.path([f((k + i / 24) / parts) for i in range(25)], color=PROTEIN if k % 2 == 0 else AIRY, width=1.7)


def folded(x, y, turn):
    """A chain that is wound to a ball."""
    return lambda t: (x + (0.12 + 0.5 * abs(math.sin(3.0 * math.pi * t))) * math.cos(9 * math.pi * t + turn),
                      y + (0.12 + 0.5 * abs(math.sin(3.0 * math.pi * t))) * math.sin(9 * math.pi * t + turn))


def opened(x, y, turn):
    def f(t):
        u, v = 2.6 * (t - 0.5), 0.2 * math.sin(4 * math.pi * t)
        return x + u * math.cos(turn) - v * math.sin(turn), y + u * math.sin(turn) + v * math.cos(turn)
    return f


def on_skin(a, wide=0.36):
    """A chain that lies in the skin of the bubble: its water parts outside, its other parts inside."""
    def f(t):
        q, r = a + wide * (t - 0.5) * 2, 1.45 + 0.17 * math.sin(5 * math.pi * t)
        return 2.12 + r * math.cos(q), 3.2 + r * math.sin(q)
    return f


@figure("e1-07-foam-of-egg-white", size=(FULL, H), panels=3, kind="particles",
        alt="Three pictures of protein in water. First the chains are wound to balls. Then they are open and lie loose in the water. In the third picture they lie around a "
            "white bubble of air, with blue parts in the water and orange parts in the air.")
def foam_of_egg_white(*panels):
    for c, words in zip(panels, ("folded", "opened by the whisk", "at the skin of a bubble"), strict=True):
        page(c, FULL / 3 - 0.13, H)
        c.path([(0.1, 1.2), (4.14, 1.2), (4.14, 5.2), (0.1, 5.2)], closed=True, color=WATER, width=0.7, fill=tint(WATER, 0.9), layer=BACK)
        c.text((2.12, 5.6), words)
    a, b, d = panels
    for x, y, turn in ((1.1, 4.2, 0.3), (3.0, 4.0, 1.4), (1.2, 2.2, 2.2), (3.1, 2.1, 0.8)):
        strand(a, folded(x, y, turn))
    for x, y, turn in ((1.9, 4.5, 0.15), (2.3, 3.5, -0.3), (1.8, 2.6, 0.25), (2.3, 1.8, -0.1)):
        strand(b, opened(x, y, turn))
    d.circle((2.12, 3.2), 1.45, color="muted", width=0.6, fill="white", layer=FILL)
    for i in range(7):
        strand(d, on_skin(2 * math.pi * i / 7))
    d.text((2.12, 3.2), "air")
    a.path([(0.1, 0.65), (0.6, 0.65)], color=PROTEIN, width=1.7)
    a.text((0.6, 0.65), "stays in water", pos="right", gap=4)
    b.path([(0.1, 0.65), (0.6, 0.65)], color=AIRY, width=1.7)
    b.text((0.6, 0.65), "avoids water", pos="right", gap=4)
