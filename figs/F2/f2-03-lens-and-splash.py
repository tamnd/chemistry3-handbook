"""F2, Chapter 3, fig:eha-lens-and-splash. The front of an eye with a contact lens, behind goggles and without them."""

import math

from _f2_03 import GLASS, GOOD, LIQUID, SKIN, drop

from chb.figlib import WIDE, figure, tint


def eye(c, x, y):
    """An eye that looks to the left, its cornea at the left, with a contact lens on it."""
    c.path([(x + 1.6 * math.cos(math.radians(a)), y + 1.6 * math.sin(math.radians(a))) for a in range(145, 34, -5)], width=2.0, color="muted")
    c.path([(x + 1.6 * math.cos(math.radians(a)), y + 1.6 * math.sin(math.radians(a))) for a in range(215, 326, 5)], width=2.0, color="muted")
    front = [(x - 1.31 - 0.62 * math.cos(math.radians(a)), y + 0.92 * math.sin(math.radians(a))) for a in range(-90, 91, 10)]
    c.path(front, color=GLASS, width=2.0)
    c.path([(x - 1.5 - 0.66 * math.cos(math.radians(a)), y + 0.8 * math.sin(math.radians(a))) for a in range(-80, 81, 10)], color=GOOD, width=1.4)
    c.polygon([(x - 0.75 + 0.3 * math.cos(math.radians(a)), y + 0.65 * math.sin(math.radians(a))) for a in range(0, 360, 12)], fill=tint(GLASS, 0.85), width=0.7)
    for s in (1, -1):
        c.polygon([(x - 2.2, y + s * 2.0), (x - 1.75, y + s * 1.15), (x - 1.45, y + s * 1.1), (x - 1.1, y + s * 1.45), (x - 0.9, y + s * 2.0)], fill=tint(SKIN, 0.7), color=SKIN, width=0.8)


@figure("f2-03-lens-and-splash", size=(WIDE, 1.9), kind="drawing",
        alt="Two eyes from the side, each with a contact lens on the cornea. In a the wall of goggles stands in front, and a drop from the left stops at it. In b "
            "there is no wall, and drops have reached the eye beside and behind the contact lens.")
def lens(c):
    c.view(0, 10.7, 0, 4.8)
    for x, letter in ((3.3, "(a)"), (9.0, "(b)")):
        eye(c, x, 2.4)
        c.text((x - 3.2, 4.4), letter, pos="right", gap=0)
        if letter == "(a)":
            c.segment((x - 2.45, 0.5), (x - 2.45, 4.0), color=GOOD, width=3.0)
            drop(c, (x - 2.95, 2.4), 0.15, angle=90)
            c.text((x - 2.45, 0.42), "goggles", pos="below", gap=2)
        else:
            drop(c, (x - 3.0, 2.4), 0.15, angle=90)
            c.path([(x - 2.72, 2.4), (x - 2.3, 2.4)], color=LIQUID, width=1.1, arrow="->")
            for a in (-62, -78, 66, 80):
                c.circle((x - 1.4 - 0.64 * math.cos(math.radians(a)), 2.4 + 0.88 * math.sin(math.radians(a))), 0.09, fill=LIQUID, color=None)
    c.path([(5.8, 1.0), (6.85, 1.85)], color="muted", width=0.6)
    c.text((5.8, 1.0), "contact lens", pos="below", gap=2)
