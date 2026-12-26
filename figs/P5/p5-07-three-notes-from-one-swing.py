"""P5, Chapter 7, fig:ram-three-notes. A fast wave with a height that breathes, and the three steady waves in it."""

import math

from _p5 import SHAKE, STRUT, page, says
from _p5_07 import N2, VIOLET, place

from chb.figlib import figure

FAST, PART = place(VIOLET) / N2, 0.6
assert round(FAST, 1) == 10.6


def whole(t):
    return (1 + PART * math.cos(math.tau * t)) * math.cos(math.tau * FAST * t)


def note(t, n):
    """The three notes: 0 is the lamp, -1 is slower by one beat of the dance, 1 is faster."""
    return (1 if n == 0 else PART / 2) * math.cos(math.tau * (FAST + n) * t)


assert all(abs(whole(t / 97) - sum(note(t / 97, n) for n in (-1, 0, 1))) < 1e-12 for t in range(200))


@figure("p5-07-three-notes-from-one-swing", size=(5.3, 3.4), kind="graph",
        alt="Above, a fast wave whose height grows and shrinks twice across the picture, with a dashed curve along its tops. Below, three waves of steady height: a high one with the beat of the lamp, a low one that is slower, and a low one that is faster.")
def notes(c):
    page(c, 5.3, 3.4)
    fx, n = lambda t: 3.3 + 4.85 * t, 900
    def curve(f, y, high, colour="ink", width=0.9, dash="solid"):
        c.path([(fx(2 * k / n), y + high * f(2 * k / n)) for k in range(n + 1)], color=colour, width=width, dash=dash)
    curve(whole, 6.9, 0.8)
    curve(lambda t: 1 + PART * math.cos(math.tau * t), 6.9, 0.8, SHAKE, 1.2, "dashed")
    c.text((3.1, 7.1), STRUT + "the dipole", pos="left", gap=0)
    c.text((3.1, 6.68), STRUT + "in the light", pos="left", gap=0)
    c.text((2.0, 5.5), "$=$")
    for y, k, words, colour in ((4.3, 0, "beat of the lamp", "ink"), (2.75, -1, "one dance slower", SHAKE), (1.6, 1, "one dance faster", SHAKE)):
        curve(lambda t, k=k: note(t, k), y, 0.8, colour)
        c.text((3.1, y), STRUT + words, pos="left", gap=0, color=colour)
    c.text((2.0, 3.5), "$+$")
    c.text((2.0, 2.15), "$+$")
    c.arrow((3.3, 0.8), (13.0, 0.8), width=0.8)
    c.text((3.3, 0.72), STRUT + "time, two dances of nitrogen", pos=-35, size="small", gap=1)
    says(c, 13.2, 0.3, "computed")
