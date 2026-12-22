"""P1, Chapter 13, fig:gas-slotted-disc. Two turning discs with a slot let one speed through."""

import math

from _p1_13 import AIR, MARK, MERCURY, PUSH, tint

from chb.figlib import FULL, figure

APART, BACK_BY, TURNS = 0.10, 10, 100                   # m, degrees, turns in a second: the numbers of the text
assert round(APART * TURNS * 360 / BACK_BY) == 360      # m/s
TALL, FLAT = 2.6, 0.62                                  # half axes of a disc that is seen from the side
Y = 1.75                                                # the height of the beam above the axle


def disc(c, x, deg, name):
    """A disc at x whose slot is `deg` behind the beam."""
    c.path([(x + FLAT * math.cos(math.radians(a)), TALL * math.sin(math.radians(a))) for a in range(0, 361, 5)],
           fill=tint(MERCURY, 0.72), width=1.0, closed=True)
    a = math.radians(90 - deg)
    p, q = [(x + FLAT * r * math.cos(a), TALL * r * math.sin(a)) for r in (0.52, 0.99)]
    c.segment(p, q, color="ink", width=3.2)
    c.text((x, TALL + 0.5), name, size="footnotesize")


@figure("p1-13-slotted-disc", size=(FULL, 2.0), kind="apparatus",
        alt="An oven with a small hole, two discs on one turning axle, and a counter. Each disc has one slot. The slot "
            "of the second disc sits a little behind that of the first one. An atom that passes the first slot meets "
            "the second one in time only when it has the right speed. A slower atom hits the second disc.")
def slotted_disc(c):
    c.segment((3.2, 0), (15.3, 0), color=MERCURY, width=3.0)
    disc(c, 5.0, 0, "disc 1")
    disc(c, 12.0, 28, "disc 2")
    c.polygon([(-0.6, Y - 1.1), (1.8, Y - 1.1), (1.8, Y + 1.1), (-0.6, Y + 1.1)], fill=tint(PUSH, 0.6), width=1.2)
    c.segment((1.8, Y - 0.12), (1.8, Y + 0.12), color=tint(PUSH, 0.6), width=2.4)
    c.text((0.6, Y), "oven")
    c.arrow((2.0, Y), (4.35, Y), color=AIR, width=1.2)
    c.arrow((5.75, Y), (11.2, Y), color=AIR, width=1.2)
    c.arrow((12.8, Y), (16.4, Y), color=AIR, width=1.2)
    c.polygon([(16.6, Y - 0.8), (18.9, Y - 0.8), (18.9, Y + 0.8), (16.6, Y + 0.8)], fill=tint(MARK, 0.75), width=1.2)
    c.text((17.75, Y), "counter")
    c.arrow((8.0, -3.1), (5.0, -3.1), width=0.6)
    c.arrow((9.0, -3.1), (12.0, -3.1), width=0.6)
    c.label((8.5, -3.1), "l", pos="center")
    c.view(-0.9, 19.2, -3.5, 3.6)
