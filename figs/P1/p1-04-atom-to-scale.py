"""P1, Chapter 4, fig:nuc-atom-to-scale. The atom of gold when its nucleus is a marble of 1 cm: the ring has a radius of 92 m."""

from _p1_04 import CELL, NEG, NUCLEUS, POS, arc_pts

from chb.figlib import BACK, WIDE, figure, tint

RING = CELL * 500 / NUCLEUS * 0.005       # m
assert round(RING) == 92
GRASS = "#4D7C0F"


@figure("p1-04-atom-to-scale", size=(WIDE, 2.9), kind="map",
        alt="A map of a park. A ring with a radius of about 90 metres is the edge of an atom of gold. A football field of 105 by 68 "
            "metres fits inside the ring. At the centre an arrow points to a marble that is one centimetre wide, too small "
            "to draw. It is the nucleus.")
def atom_to_scale(c):
    k = 1 / 50
    r = RING * k
    c.circle((0, 0), r, color=NEG, width=1.3, fill=tint(NEG, 0.92), layer=BACK)
    x, y = 52.5 * k, 34 * k
    c.polygon([(-x, -y), (x, -y), (x, y), (-x, y)], color=GRASS, width=0.8, fill=tint(GRASS, 0.82))
    c.segment((0, -y), (0, y), color=GRASS, width=0.6)
    c.circle((0, 0), 9.15 * k, color=GRASS, width=0.6)
    for s in (1, -1):
        c.path([(s * x, 20.15 * k), (s * (x - 16.5 * k), 20.15 * k), (s * (x - 16.5 * k), -20.15 * k), (s * x, -20.15 * k)],
               color=GRASS, width=0.6)
    c.circle((0, 0), 0.012, color=None, fill=POS)
    c.arrow((2.35, 1.15), (0.05, 0.03), color=POS, width=0.8)
    c.text((2.35, 1.2), "the nucleus: a marble, 1 cm wide", pos="right", gap=2, color=POS)
    c.text((2.35, 0.1), "football field, 105 m long", pos="right", gap=2, color=GRASS)
    c.segment((x, 0.1), (2.3, 0.1), color=GRASS, width=0.5)
    c.path(arc_pts(0, 0, r, -40, -40, n=1), color=NEG)
    c.text((1.75, -1.15), "the edge of the atom, about 90 m away", pos="right", gap=2, color=NEG)
    c.segment((-1.9, -2.15), (-0.9, -2.15), color="ink", width=1.4)
    c.text((-0.9, -2.15), "50 m", pos="right", gap=3)
