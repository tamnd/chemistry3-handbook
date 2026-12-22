"""P1, Chapter 11, fig:sha-two-pictures. Two pictures of an atom with two bonds to hydrogen: four equal groups, or two p clouds."""

import numpy as np

from chb.figlib import WIDE, figure

PAIR = "accent!14!white"
RADIUS = 1.0


def cloud(c, turn):
    """A p cloud as two drops, one on each side of the nucleus. The outline is r = cos^2 of the angle to the axis."""
    for side in (0, 180):
        t = np.radians(np.linspace(-90, 90, 61))
        r = RADIUS * np.cos(t) ** 2
        a = t + np.radians(turn + side)
        c.polygon([(float(x), float(y)) for x, y in zip(r * np.cos(a), r * np.sin(a), strict=True)], fill=PAIR,
                  color="accent", width=0.9)


def hydrogen(c, turn, far):
    p = (far * np.cos(np.radians(turn)), far * np.sin(np.radians(turn)))
    c.circle(p, 0.17, fill="white", color="ink", width=0.9)
    c.label(p, r"\mathrm{H}", pos="center")


def corner(c, start, end, words):
    t = np.radians(np.linspace(start, end, 25))
    c.path([(0.42 * float(np.cos(x)), 0.42 * float(np.sin(x))) for x in t], color="ink", width=0.9)
    c.text((0, -0.62 if start < -140 else -0.86), words, pos="center")


@figure("p1-11-two-pictures", size=(WIDE, 1.9), panels=2, share=False, kind="orbital",
        alt="Left, an atom A with two bonds down to two H and two lone pairs up, and the angle 109.5 degrees between the bonds. "
            "Right, the same atom with two p clouds, each made of two drops, that cross at a right angle. An H sits at the "
            "end of one drop of each cloud, and the angle is 90 degrees.")
def two_pictures(a, b):
    half = 109.47 / 2
    for s in (-1, 1):
        t = np.radians(np.linspace(-90, 90, 61))
        r = 0.8 * np.cos(t) ** 2
        q = t + np.radians(90 + s * 38)
        a.polygon([(float(x), float(y)) for x, y in zip(r * np.cos(q), r * np.sin(q), strict=True)], fill=PAIR,
                  color="accent", width=0.9)
        end = np.radians(-90 + s * half)
        a.segment((0, 0), (0.95 * float(np.cos(end)), 0.95 * float(np.sin(end))), color="ink", width=1.4)
        hydrogen(a, -90 + s * half, 1.1)
    corner(a, -90 - half, -90 + half, "109.5°")
    for turn in (-45, -135):
        cloud(b, turn)
        hydrogen(b, turn, 1.1)
    corner(b, -135, -45, "90°")
    for c, words in ((a, "four equal groups"), (b, "two p clouds")):
        c.circle((0, 0), 0.17, fill="white", color="ink", width=0.9)
        c.label((0, 0), r"\mathrm{A}", pos="center")
        c.view(-1.3, 1.3, -1.0, 1.0)
        c.caption = words
