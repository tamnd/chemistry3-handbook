"""F3, Chapter 6, fig:prp-ball-layers. The skin of a ball that is wider by 1 percent, and the same skin spread out flat."""

from math import pi

from _f3_06 import MEAN, READ, block

from chb.figlib import FULL, figure, tint

SKIN = 4 * pi * 1.5 ** 2 * 0.015                       # cm3
BALL = pi / 6 * 3 ** 3
assert f"{BALL:.2f} {SKIN:.2f} {100 * SKIN / BALL:.0f} {pi / 6 * 3.03 ** 3:.2f} {100 * (1.01 ** 3 - 1):.2f}" == "14.14 0.42 3 14.57 3.03"
SIDE = (4 * pi) ** 0.5 * 1.5                           # the side of a square with the area of the ball
assert f"{SIDE:.1f}" == "5.3"


@figure("f3-06-ball-layers", size=(FULL * 0.9, 2.4), panels=2, cols=2, kind="graph",
        alt="On the left a ball with a radius of 15 millimetres and a thin red skin of 0.15 millimetres. On the right the skin as a flat square plate, "
            "53 millimetres on a side and 0.15 millimetres thick: 0.42 cubic centimetres, 3 percent of the ball.")
def ball_layers(cs):
    c, z = cs
    c.circle((0, 0), 1.53, color=MEAN, width=0.6, fill=MEAN)
    c.circle((0, 0), 1.5, color=None, fill=tint(READ, 0.75))
    c.arrow((0, 0), (1.06, 1.06), width=0.9)
    c.text((0.25, 0.75), "15 mm", pos="left", gap=0)
    c.text((0, -0.6), r"14.14 cm$^3$")
    c.segment((1.52, 0), (2.0, 0), color=MEAN, width=0.7)
    c.text((2.05, 0), "0.15 mm", pos="right", gap=0, color=MEAN)
    c.caption = "around the ball"
    s, dx, dy = 3.4, 1.3, 1.1
    z.polygon([(0, 0), (s, 0), (s + dx, dy), (dx, dy)], color=MEAN, width=0.7, fill=tint(MEAN, 0.55))
    block(z, 0, -0.05, s, 0.05, MEAN, light=0.0, width=0.5)
    z.text((s / 2, -0.4), "53 mm", color=MEAN)
    z.text((s + dx / 2 + 0.25, dy / 2 - 0.1), "53 mm", pos="right", gap=0, color=MEAN)
    z.text((s / 2 + dx / 2, 1.9), r"0.42 cm$^3$, or 3\% of the ball")
    z.segment((0, -1.5), (0, -1.5), width=0.1)
    z.caption = "spread out flat"
