"""P1, Chapter 4, fig:nuc-head-on-hill. The energy that it costs to bring an alpha particle to the distance r from a gold
centre, for a point, for a ball of 60 fm and for a ball as large as the atom (computed)."""

from _p1_04 import ALPHA, CELL, HILL, NEAR, POS, under

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

BALL = 60.0


def ball(r, size):
    return HILL / r if r > size else HILL * (1.5 - 0.5 * (r / size) ** 2) / size


assert f"{ball(0, BALL):.1f}" == "5.7" and ball(0, CELL * 500) < 0.003


@figure("p1-04-head-on-hill", size=(WIDE, 2.6), aspect="auto", kind="energy-profile",
        alt="The energy in megaelectronvolts, from 0 to 12, against the distance from the centre in femtometres, from 0 to "
            "200. The curve of a point charge climbs steeply to the left and meets the level line of the particle, 7.69, at "
            "29.6 femtometres. The hill of a ball with a radius of 60 femtometres is flat in the middle and only 5.7 high, "
            "below the level. The hill of a ball as large as the atom lies on the axis.")
def head_on_hill(c):
    pl.plot_frame(c, 0, 200, 0, 12, x="", y="", xticks=(0, 50, 100, 150, 200), yticks=(0, 4, 8, 12))
    c.segment((NEAR, 0), (NEAR, ALPHA), color="muted", width=0.6, dash="dashed")
    c.segment((NEAR, ALPHA), (200, ALPHA), color="ink", width=1.0)
    c.path([(r, HILL / r) for r in [HILL / 12 + 0.6 * i for i in range(303)] if r <= 200], color=POS, width=1.6)
    c.path([(r, ball(r, BALL)) for r in range(0, 201)], color=POS, width=1.0, dash="dashed")
    c.segment((0, 0.03), (200, 0.03), color=POS, width=1.6)
    c.point((NEAR, ALPHA), color="ink", r=2.2)
    c.arrow((195, ALPHA + 0.55), (172, ALPHA + 0.55), color="ink", width=0.8)
    c.text((112, ALPHA), "the alpha particle has 7.69 MeV", pos="above", gap=2)
    c.text((NEAR, 1.0), "29.6 fm", pos="right", gap=3)
    c.text((22, 11.2), "point", pos="right", gap=3, color=POS)
    c.text((72, 4.0), "ball with a radius of 60 fm", pos="right", gap=3, color=POS)
    c.text((130, 0.1), "ball as large as the atom", pos="above", gap=2, color=POS)
    c.text((0, 12), "energy, in MeV", pos="above right", gap=3)
    under(c, 100, 0, "distance from the centre, in fm")
