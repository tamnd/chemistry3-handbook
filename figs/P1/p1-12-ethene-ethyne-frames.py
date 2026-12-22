"""P1, Chapter 12, fig:mag-ethene-ethyne-frames. The frame of sigma bonds and the pi bonds of ethene and ethyne."""

import math

from _p1_12 import DOWN, UP

from chb.figlib import FULL, figure, tint

SCALE = 0.0125                      # cm for one pm
CC2, CC3, CH = 133.9, 120.3, 107.0   # the C-H length only places the letters
HALF = 117.6 / 2                    # half of the measured angle H-C-H


def atom(c, p, name):
    c.circle(p, 0.2, fill="white", color=None)
    c.label(p, rf"\mathrm{{{name}}}", pos="center")


def cloud(c, x, y, wide, sign):
    """One half of a pi cloud, a rounded strip above or below the line."""
    a, b = 0.24, 0.92
    pts = [(x + wide * math.cos(math.radians(t)),
            y + sign * ((a + b) / 2 + (b - a) / 2 * math.sin(math.radians(t)))) for t in range(0, 360, 6)]
    c.path(pts, closed=True, fill=tint(DOWN if sign > 0 else UP, 0.6), color=DOWN if sign > 0 else UP, width=0.8)


@figure("p1-12-ethene-ethyne-frames", size=(FULL, 2.2), kind="structure",
        alt="Three drawings. Ethene from above: two carbon atoms and four hydrogen atoms in one plane, the frame of sigma bonds. "
            "Ethene from the side: the same frame edge on, with one half of the pi cloud above the plane and the other half "
            "below. Ethyne: four atoms on a line, with a pi cloud above and below and a second one in front and behind.")
def frames(c):
    c.fixed = 1.0
    h = SCALE * CC2 / 2
    c.segment((-h, 0), (h, 0), color="ink", width=1.4)
    for s in (-1, 1):
        for t in (-1, 1):
            q = (s * (h + SCALE * CH * math.cos(math.radians(HALF))), t * SCALE * CH * math.sin(math.radians(HALF)))
            c.segment((s * h, 0), q, color="ink", width=1.4)
            atom(c, q, "H")
        atom(c, (s * h, 0), "C")
    c.text((0, 1.5), "ethene from above", pos="above", gap=2)
    c.text((0, -1.35), "the frame of σ bonds", pos="below", gap=2)
    x = 4.6
    for s in (1, -1):
        cloud(c, x, 0, 1.45, s)
    c.segment((x - 1.55, 0), (x + 1.55, 0), color="ink", width=1.4)
    for s in (-1, 1):
        atom(c, (x + s * h, 0), "C")
        atom(c, (x + s * 1.6, 0), "H")
    c.text((x, 1.5), "ethene from the side", pos="above", gap=2)
    c.text((x, -1.35), "one π bond", pos="below", gap=2)
    x, h = 9.4, SCALE * CC3 / 2
    for s in (1, -1):
        cloud(c, x, 0, 1.35, s)
    pts = [(x + 1.2 * math.cos(math.radians(t)), 0.2 * math.sin(math.radians(t))) for t in range(0, 360, 6)]
    c.path(pts, closed=True, fill=tint(DOWN, 0.35), color=DOWN, width=0.7)
    end = h + SCALE * 106
    c.segment((x - end, 0), (x + end, 0), color="ink", width=1.4)
    for s in (-1, 1):
        atom(c, (x + s * h, 0), "C")
        atom(c, (x + s * end, 0), "H")
    c.text((x, 1.5), "ethyne", pos="above", gap=2)
    c.text((x, -1.35), "two π bonds", pos="below", gap=2)
