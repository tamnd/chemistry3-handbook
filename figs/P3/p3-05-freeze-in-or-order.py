"""P3, Chapter 5, fig:low-freeze. A rod with two ways to lie, at three temperatures: two hollows with a wall between them."""

import math

from _p3_05 import CARBON, HEAT, STOCK, WORK, ball, curve, page, rod, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def ground(u):
    """The energy of a rod against its direction: two hollows, the left one a little lower."""
    return 2.0 * (1 - (u / 1.0) ** 2) ** 2 + 0.17 * u


@figure("p3-05-freeze-in-or-order", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Three panels, each with two hollows and a wall between them. Near the melting point the shaking reaches nearly over the wall, and a ball goes both ways. In the middle the shaking is lower and few get over. Near "
            "zero there is no shaking, and one ball stays in the left hollow and one in the right one.")
def freeze(c):
    page(c, FULL, 2.6)
    data = (("near melting", "can turn", 1.75, HEAT), ("colder", "seldom turns", 0.85, STOCK), ("near zero", "stuck", 0.0, WORK))
    for k, (name, state, shake, col) in enumerate(data):
        x0 = 2.3 + 4.45 * k

        def at(u, h, x0=x0):
            return x0 + 1.25 * u, 1.75 + 1.05 * h

        low = curve(ground, -1.42, 1.42, 120)
        if shake:
            for s in (-1, 1):
                part = [(u, ground(u)) for u in [s * (0.02 + 0.0075 * n) for n in range(190)] if ground(u) <= shake + 0.17 * s]
                c.path([at(*p) for p in [*part, (part[-1][0], shake + 0.17 * s), (part[0][0], shake + 0.17 * s)]], closed=True, fill=tint(col, 0.75), color=None)
        c.path([at(*p) for p in low], color="ink", width=1.6)
        for s in (-1, 1):
            u = s * 1.0
            y = ground(u) + (0.55 * shake if s < 0 else 0.3 * shake) + 0.24
            ball(c, *at(u, y), 0.17, tint(CARBON, 0.35))
            rod(c, x0 + 1.25 * s, 1.15, 0.0 if s < 0 else math.pi, r=0.2)
        if shake > 1:
            c.arrow(at(-0.75, 2.45), at(0.75, 2.45), color=col, width=1.4, both=True)
        elif shake:
            c.arrow(at(-0.75, 2.45), at(0.75, 2.45), color=col, width=1.0, both=True, dash="dashed")
        words(c, x0, 6.15, name, col)
        words(c, x0, 5.45, state)
    words(c, 6.75, 0.35, "the two ways to lie; the left one is a little lower", "mutedtext")
