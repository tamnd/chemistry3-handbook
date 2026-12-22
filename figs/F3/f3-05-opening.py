"""F3, Chapter 5, fig:bud-opening. The cup with 50 mL of water on the scale, and the two densities on one axis."""

from _f3_04 import kitchen_scale
from _f3_05 import DENSITY, MEAN, READ, WATER, cup, syringe

from chb.figlib import BACK, FULL, figure


@figure("f3-05-opening", size=(FULL * 0.95, 2.6), kind="story",
        alt="Left, a syringe above a cup on a kitchen scale; the display shows 50.7 grams after five fills of 10 millilitres. Right, "
            "an axis of density from 0.99 to 1.02 grams in a millilitre with two points: 0.998 from the table and 1.015 from the "
            "kitchen, 1.7 percent apart.")
def opening(c):
    c.segment((-5, 0), (5, 0), color="muted", width=0.8, layer=BACK)
    top = kitchen_scale(c, 0, 0, "50.7 g", w=7.5)
    cup(c, 0, top + 0.05, 4.2, 4.2, 0.6)
    syringe(c, 0, 7.6, -1, 5, k=0.8)
    c.text((1.6, 10.6), "5 fills of 10 mL", pos="right", gap=0)
    x0, unit = 10.0, 380.0

    def x(v):
        return x0 + unit * (v - 0.99)

    c.segment((x(0.99), 2.6), (x(1.02), 2.6), width=0.8)
    for v in (0.99, 1.0, 1.01, 1.02):
        c.segment((x(v), 2.6), (x(v), 2.35), width=0.8)
        c.text((x(v), 1.8), f"{v:.2f}", size="footnotesize")
    c.text((x(1.005), 0.7), "density, in g/mL")
    for v, colour, words, up in ((WATER[20], READ, "table", 5.6), (DENSITY, MEAN, "kitchen", 5.6)):
        c.segment((x(v), 2.6), (x(v), up), color=colour, width=0.9, dash="dashed")
        c.point((x(v), 2.6), color=colour, r=3.0)
        c.text((x(v), up + 1.5), words, color=colour)
        c.text((x(v), up + 0.6), f"{v:.3f}", color=colour)
    c.arrow((x(1.0066) + 0.95, 4.2), (x(DENSITY) - 0.1, 4.2), width=0.9)
    c.arrow((x(1.0066) - 0.95, 4.2), (x(WATER[20]) + 0.1, 4.2), width=0.9)
    c.text((x(1.0066), 4.2), r"1.7\%")
