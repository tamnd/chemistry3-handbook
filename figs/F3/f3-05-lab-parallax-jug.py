"""F3, Chapter 5, fig:bud-lab-parallax-jug. One millimetre of height in a jug and in a syringe."""

from math import pi

from _f3_05 import CM, MEAN, MILLIMETRE, R, READ, syringe

from chb.figlib import FULL, figure, tint

assert f"{MILLIMETRE:.1f} {100 * MILLIMETRE / 500:.1f} {pi * R * R * 0.1:.2f}" == "7.9 1.6 0.18"
LEVEL = 500 / (pi * 25)                                # the height of 500 mL in a jug that is 10 cm wide


@figure("f3-05-lab-parallax-jug", size=(FULL * 0.9, 2.7), kind="apparatus",
        alt="Two vessels drawn to one scale. A jug, 10 centimetres wide, filled to 6.4 centimetres, with a red slice at the surface: 1 millimetre "
            "of height holds 7.9 millilitres. A syringe, 1.5 centimetres wide, with a red slice at the plunger: 0.18 millilitres.")
def lab_parallax_jug(c):
    c.polygon([(-5, 0), (5, 0), (5, LEVEL), (-5, LEVEL)], color=None, fill=tint(READ, 0.6))
    c.polygon([(-5, LEVEL - 0.1), (5, LEVEL - 0.1), (5, LEVEL), (-5, LEVEL)], color=MEAN, width=0.6, fill=MEAN)
    c.path([(-5.7, 9.2), (-5, 8.6), (-5, 0), (5, 0), (5, 9)], width=1.1)
    c.path([(5, 7.9), (6.8, 7.4), (6.8, 2.0), (5, 1.5)], width=1.1)
    c.path([(5, 7.2), (6.2, 6.9), (6.2, 2.5), (5, 2.2)], width=1.1)
    c.arrow((0, 3), (-4.95, 3), width=0.8)
    c.arrow((0, 3), (4.95, 3), width=0.8)
    c.text((0, 3.6), "10 cm")
    c.text((0, LEVEL + 0.7), "1 mm of height: 7.9 mL", color=MEAN)
    x, tip = 13.5, 9.0
    syringe(c, x, tip, 1, 10)
    y = tip - 10 * CM
    c.polygon([(x - R, y), (x + R, y), (x + R, y + 0.1), (x - R, y + 0.1)], color=MEAN, width=0.6, fill=MEAN)
    c.text((x + 1.3, y + 0.05), "1 mm: 0.18 mL", pos="right", gap=0, color=MEAN)
    c.text((x + 1.3, 6.6), "1.5 cm wide", pos="right", gap=0)
    c.segment((-7, 0), (20.5, 0), color="muted", width=0.7)
