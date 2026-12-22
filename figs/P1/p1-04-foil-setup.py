"""P1, Chapter 4, fig:nuc-foil-setup. The box of geiger1913, after the words and Fig. 1 of the paper, seen from above."""

import math

from _p1_04 import GLOW, GOLD, METAL, POS, arc_pts

from chb.figlib import BACK, WIDE, figure, tint

R = 1.75        # the circle on which the screen moves


def polar(r, a):
    return r * math.cos(math.radians(a)), r * math.sin(math.radians(a))


def microscope(c, a, ghost=False):
    """The screen S and the microscope M at the angle a."""
    u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    v = (-u[1], u[0])

    def at(r, s):
        return u[0] * r + v[0] * s, u[1] * r + v[1] * s

    line = {"color": "muted", "width": 0.6, "dash": "dashed"} if ghost else {"color": "ink", "width": 0.7}
    for r0, r1, h in ((R + 0.06, R + 0.75, 0.17), (R + 0.75, R + 1.15, 0.11)):
        c.polygon([at(r0, -h), at(r1, -h), at(r1, h), at(r0, h)], fill=None if ghost else tint(METAL, 0.6), **line)
    c.segment(at(R, -0.24), at(R, 0.24), color=tint(GLOW, 0.5) if ghost else GLOW, width=2.6)


@figure("p1-04-foil-setup", size=(WIDE, 2.75), kind="apparatus",
        alt="The apparatus of Geiger and Marsden seen from above. A source in a lead box sends a narrow beam to the right "
            "through a hole. The beam meets a thin gold foil in the middle. Most of it goes straight on. One path turns "
            "by 50 degrees and hits a small screen in front of a microscope. The microscope can go around the foil on a "
            "circle, and a dashed copy stands at 120 degrees, on the side of the source.")
def foil_setup(c):
    c.path(arc_pts(0, 0, R, -20, 146), color="muted", width=0.6, dash="dotted")
    # the source in its box of lead, and the hole
    c.rounded_rect(-3.5, -0.42, -2.5, 0.42, 0.05, color="ink", width=0.7, fill=tint(METAL, 0.35))
    c.polygon([(-3.05, -0.09), (-2.49, -0.09), (-2.49, 0.09), (-3.05, 0.09)], color=None, fill="white")
    c.circle((-3.08, 0), 0.12, color=None, fill=POS)
    for s in (1, -1):
        c.segment((-1.7, 0.08 * s), (-1.7, 0.5 * s), color="ink", width=2.0)
    # the beam
    c.polygon([(-2.96, -0.03), (0, -0.05), (0, 0.05), (-2.96, 0.03)], color=None, fill=tint(POS, 0.35), layer=BACK)
    c.arrow((0.05, 0), (3.1, 0), color=POS, width=1.6)
    c.segment((0, -0.55), (0, 0.55), color=GOLD, width=2.4)
    # one that turns
    c.arrow((0, 0), polar(R - 0.06, 50), color=POS, width=0.8)
    c.path(arc_pts(0, 0, 0.95, 0, 50), color="ink", width=0.6)
    c.label(polar(1.13, 25), r"\theta", pos="center")
    microscope(c, 50)
    microscope(c, 120, ghost=True)
    c.path(arc_pts(0, 0, R + 1.4, 62, 108), color="muted", width=0.8)
    c.arrow(polar(R + 1.4, 106), polar(R + 1.4, 109), color="muted", width=0.8)
    # names
    c.text((-3.0, -0.44), "source in a box of lead", pos="below", gap=3)
    c.text((-1.7, 0.5), "hole", pos="above", gap=3)
    c.text((0, -0.57), "gold foil", pos="below", gap=3)
    c.text((3.15, 0), "nearly all", pos="right", gap=2)
    c.text(polar(R + 0.02, 41), "screen", pos="right", gap=5, color=GLOW)
    c.text(polar(R + 1.0, 45), "microscope", pos="right", gap=5)
