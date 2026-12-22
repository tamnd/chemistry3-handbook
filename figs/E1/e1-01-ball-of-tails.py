"""E1, Chapter 1, fig:soa-ball-of-tails. A ball of surfactant molecules cut open, with the length of a stretched tail of 12 carbon atoms."""

from _e1 import page, water
from _e1_01 import STRUT, polar
from _e1_tails import ball

from chb.figlib import WIDE, figure

STEP, CARBONS = 0.126, 12                    # nm along the zigzag, and the number of carbon atoms
TAIL_NM = round(STEP * CARBONS, 1)
assert TAIL_NM == 1.5
SCALE = 1.35                                 # cm for a nanometre


@figure("e1-01-ball-of-tails", size=(WIDE, 2.75), kind="drawing",
        alt="A ball of surfactant molecules in water, cut open. Sixteen blue heads with a minus stand in a circle, and their grey tails point to the "
            "middle. One tail is marked with 1.5 nanometres, and the whole core of tails with 3 nanometres.")
def ball_of_tails(c):
    page(c, WIDE, 2.75)
    water(c, 0.1, 0.1, 10.7, 6.85, skin=False)
    p, r, core = (4.2, 3.75), 0.24, 0.1
    long = SCALE * TAIL_NM - core
    ball(c, p, 16, length=long, r=r, core=core, bend=16)
    c.arrow((p[0] - SCALE * TAIL_NM, 0.75), (p[0] + SCALE * TAIL_NM, 0.75), both=True, width=1.0)
    c.text((p[0], 0.42), STRUT + "3.0 nm of tails")
    for s in (-1, 1):
        c.segment((p[0] + s * SCALE * TAIL_NM, 0.65), (p[0] + s * SCALE * TAIL_NM, p[1] - 0.5), color="muted", width=0.6, dash="dashed")
    c.arrow((7.05, p[1]), (7.05, p[1] + SCALE * TAIL_NM), both=True, width=1.0)
    c.text((7.2, p[1] + 1.0), STRUT + "one tail: 1.5 nm", pos="right")
    for y in (p[1], p[1] + SCALE * TAIL_NM):
        c.segment((p[0] + 0.3, y), (7.15, y), color="muted", width=0.6, dash="dashed")
    q = polar(p, -45, SCALE * TAIL_NM + 0.45)
    c.segment(q, (7.1, 1.9), color="muted", width=0.7)
    c.text((7.2, 1.9), STRUT + "heads in the water", pos="right")
