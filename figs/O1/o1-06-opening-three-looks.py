"""O1, Chapter 6, fig:mir-opening. One screen seen three times through the same sunglasses: black, light behind the sugar water, and
black there again after a further turn."""

import math

from _o1_06 import grey, page, polar, sweep, words

from chb.figlib import FULL, figure, physics

COLOURS = "real"
GREEN = (0x5F, 0xC9, 0x6B)
TURN = 40.0                     # degrees with the clock that the sugar water turns green light


def field(angle):
    """The colour of the green field for a swing of the light that is `angle` away from black. The light that passes is the
    share sin^2, and a screen shows it with the power 1/2.2."""
    k = math.sin(math.radians(angle)) ** 2
    k = max(k, 0.004) ** (1 / 2.2)
    return "#" + "".join(f"{round(v * k):02X}" for v in GREEN)


def goggles(c, x, y, turn):
    """Sunglasses with a mark for the slot of the lens, turned with the clock."""
    def at(u, v):
        a, b = polar(-turn, u), polar(90 - turn, v)
        return x + a[0] + b[0], y + a[1] + b[1]
    for s in (-1, 1):
        o = at(0.52 * s, 0)
        c.circle(o, 0.36, n=50, fill="#3A3F47", color="ink", width=1.4)
        c.segment(at(0.52 * s, -0.27), at(0.52 * s, 0.27), color="#E8EDF3", width=1.4)
        c.path([at(0.86 * s, 0.08), at(1.12 * s, 0.14)], color="ink", width=1.8)
    c.path([at(-0.18, 0.08), at(0, 0.16), at(0.18, 0.08)], color="ink", width=1.6)


def screen(c, x, y, outer, inner=None):
    """A screen with its lower left corner at (x, y), and the glass in front of it with the colour of the field behind it."""
    c.rounded_rect(x, y, x + 4.0, y + 2.75, 0.12, fill="#23272E", color="ink", width=1.0)
    c.path([(x + 0.17, y + 0.17), (x + 3.83, y + 0.17), (x + 3.83, y + 2.58), (x + 0.17, y + 2.58)], closed=True, fill=outer, color=None)
    c.path([(x + 1.5, y), (x + 2.5, y), (x + 2.7, y - 0.3), (x + 1.3, y - 0.3)], closed=True, fill="#23272E", color="ink", width=1.0)
    if inner:
        u, v = x + 2.0, y - 0.3
        c.path([(u - 0.62, v), (u + 0.62, v), (u + 0.7, v + 2.0), (u - 0.7, v + 2.0)], closed=True, fill=inner, color="#C9D2DC", width=1.8)
        for m in (-1, 1):
            c.segment((u + 0.7 * m, v + 2.0), (u + 0.73 * m, v + 2.45), color="#C9D2DC", width=1.8)
        physics.ellipse(c, (u, v + 2.0), 0.7, 0.07, fill=inner, color="#C9D2DC", width=1.0)


@figure("o1-06-opening-three-looks", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="The same screen three times. First it is black. Then a glass of sugar water stands in front of it, and the field behind the "
            "glass is green while the rest is black. At last the sunglasses are turned with the clock: the field behind the glass is black, and "
            "the rest of the screen is green.")
def three_looks(c):
    page(c, FULL, 2.3)
    looks = ((field(0), None, 0, "at first"), (field(0), field(TURN), 0, "with sugar water"),
             (field(TURN), field(0), TURN, "glasses turned further"))
    for k, (outer, inner, turn, text) in enumerate(looks):
        x = 0.25 + 4.48 * k
        screen(c, x, 2.35, outer, inner)
        goggles(c, x + 2.0, 1.05, turn)
        words(c, x + 2.0, 5.5, text)
        if turn:
            sweep(c, x + 2.0, 1.05, 1.32, 95, 95 + turn, width=1.4)
    grey(c, 2.25, 0.12, "the white line is the slot")


