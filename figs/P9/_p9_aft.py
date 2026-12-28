"""Shared by the figures of Chapter 4 of P9: boxes with spins, a dark room, rings of carbon. The map comes from _p9_jab.

A box is an orbital, an arrow in it is an electron, and the side to which the arrow points is its spin. The two arrows are a shorthand for a state.
"""

from _p9_jab import FILL, GREY, INK, SPIN, STAR, ball, bold, card, math, np, star, tint, words

NIGHT = "#1E293B"                        # a dark room
PALEGREEN = "#86EFAC"                    # the light of the star on the ceiling
SEA = "#5EEAD4"                          # the light of the frozen tube
HC = 1239.8419843320026                  # eV nm
UNIT = "$\\mathrm{s^{-1}}$"


def box(c, x, y, side=0.86, color=INK, fill="white", width=1.2):
    """An orbital: a box with its middle at (x, y)."""
    h = side / 2
    c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill=fill, color=color, width=width, layer=FILL)


def spin(c, x, y, up=True, color=INK, h=0.6, width=1.8):
    """An electron with its spin."""
    s = 1 if up else -1
    c.arrow((x, y - s * h / 2), (x, y + s * h / 2), color=color, width=width)


def orbital(c, x, y, spins=(), side=0.86, color=INK, fill="white", hue=INK):
    """A box with one or two electrons, spins as "u" and "d"."""
    box(c, x, y, side, color, fill)
    for k, s in enumerate(spins):
        spin(c, x + (0 if len(spins) == 1 else (-0.19 if k == 0 else 0.19) * side / 0.86), y, s == "u", color=hue, h=0.7 * side)


def night(c, x0, y0, x1, y1):
    card(c, x0, y0, x1, y1, color=NIGHT, fill=NIGHT)


def glowing(c, pts, color, rounds=((9.0, 0.75), (5.5, 0.45)), width=2.2):
    """A line that shines in the dark: wide dull strokes under a narrow bright one."""
    for w, k in rounds:
        c.path(pts, color=mix(color, NIGHT, k), width=w)
    c.path(pts, color=color, width=width)


def mix(a, b, k):
    """The colour a with the part k of the colour b."""
    p, q = (tuple(int(s[i:i + 2], 16) for i in (1, 3, 5)) for s in (a, b))
    return "#" + "".join(f"{round(u + k * (v - u)):02X}" for u, v in zip(p, q, strict=True))


def rings(c, x, y, r=0.5, color=INK, width=1.6):
    """Two six-membered rings that share a side, with the middle of the shared side at (x, y). Returns the corner at the upper right for an atom."""
    s = r * math.sqrt(3) / 2
    for m in (-s, s):
        pts = [(x + m + r * math.sin(math.pi * k / 3), y + r * math.cos(math.pi * k / 3)) for k in range(6)]
        c.path([*pts, pts[0]], color=color, width=width)
        for k in ((1, 3, 5) if m < 0 else (0, 2, 4)):
            a, b = pts[k], pts[(k + 1) % 6]
            if m > 0 and k == 4:
                continue
            u, v = x + m, y
            c.segment((a[0] + 0.16 * (u - a[0]), a[1] + 0.16 * (v - a[1])), (b[0] + 0.16 * (u - b[0]), b[1] + 0.16 * (v - b[1])), color=color, width=width)
    return x + 2 * s, y + r / 2


__all__ = ["FILL", "GREY", "HC", "INK", "NIGHT", "PALEGREEN", "SEA", "SPIN", "STAR", "UNIT", "ball", "bold", "box", "card", "glowing", "math", "mix", "night", "np", "orbital", "rings", "spin", "star", "tint", "words"]
