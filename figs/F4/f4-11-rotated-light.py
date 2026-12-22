"""F4, Chapter 11, fig:han-light. How the sign plus or minus is measured: a lamp, two films and a tube with a solution."""

import math

from _f4_06 import polar
from _f4_11 import PLACE, note, page, tint

from chb.figlib import FULL, figure, physics

COLOURS = "real"
TURN = 52.7 * 0.20 * 1.0            # degrees: D-glucose, 20 g in 100 mL, a tube of one decimetre (PubChem 5793: +52.7)
LIGHT, FILM = "#B45309", "#475569"


def film(c, x, y, h=0.95):
    """A round film, seen from the side at a slant."""
    physics.ellipse(c, (x, y), 0.26, h, fill=tint(FILM, 0.78), color=FILM, width=1.0)


def dial(c, x, y, angle, r=0.62):
    """What an eye behind the film sees: the direction in which the light swings, angle degrees with the clock."""
    c.circle((x, y), r, n=60, color="muted", fill="white", width=0.8)
    c.segment((x, y - r), (x, y + r), color="light", width=0.8)
    a, b = polar(90 - angle, r * 0.86), polar(270 - angle, r * 0.86)
    c.segment((x + b[0], y + b[1]), (x + a[0], y + a[1]), color=LIGHT, width=1.8)


@figure("f4-11-rotated-light", size=(FULL, 2.2), aspect="auto", kind="apparatus",
        alt="From left to right: a lamp, a round film, a glass tube with a solution, a second round film, and an eye that looks back to the lamp. "
            "Three round dials below show the swing of the light: in every direction after the lamp, upright after the first film, and turned a "
            "little with the clock after the tube.")
def rotated_light(c):
    page(c, FULL, 2.2)
    y = 4.05
    c.segment((1.3, y), (12.2, y), color=tint(LIGHT, 0.45), width=3.0)
    c.circle((0.85, y), 0.42, n=50, fill=tint("#F2C230", 0.35), color="ink", width=1.0)
    for k in range(8):
        a, b = polar(45 * k, 0.52), polar(45 * k, 0.74)
        c.segment((0.85 + a[0], y + a[1]), (0.85 + b[0], y + b[1]), color=LIGHT, width=1.0)
    film(c, 3.0, y)
    c.path([(4.5, y - 0.5), (8.9, y - 0.5), (8.9, y + 0.5), (4.5, y + 0.5)], closed=True, fill=tint("accent", 0.82), color="ink", width=1.0)
    c.segment((4.5, y), (8.9, y), color=tint(LIGHT, 0.45), width=3.0)
    for x in (4.5, 8.9):
        c.segment((x, y - 0.6), (x, y + 0.6), color="ink", width=1.8)
    film(c, 10.3, y)
    x = 12.6                                            # an eye that looks back to the lamp
    c.path([(x - 0.24, y), (x, y + 0.15), (x + 0.24, y), (x, y - 0.15)], closed=True, width=0.8, fill="white")
    c.circle((x - 0.07, y), 0.08, n=24, fill="ink", color=None)
    for x, words in ((0.85, "lamp"), (3.0, "first film"), (6.7, "solution"), (10.3, "second film"), (12.55, "eye")):
        note(c, (x, 5.3), words)
    for k in range(6):
        a = polar(30 * k, 0.5)
        c.segment((1.95 - a[0], 1.75 - a[1]), (1.95 + a[0], 1.75 + a[1]), color=LIGHT, width=1.0)
    c.circle((1.95, 1.75), 0.62, n=60, color="muted", width=0.8)
    dial(c, 3.75, 1.75, 0)
    dial(c, 9.6, 1.75, TURN)
    assert math.isclose(TURN, 10.54)
    note(c, (1.95, 0.78), "all directions")
    note(c, (4.0, 0.78), "one")
    note(c, (9.6, 0.78), r"turned by 10.5°")
    for x in (1.95, 3.75, 9.6):
        c.segment((x, 2.45), (x, y - 0.1), color="light", width=0.7, dash="dashed", layer=0)
    c.text((9.6, 0.28), r"\strut with the clock: (+)", color=PLACE[2])
