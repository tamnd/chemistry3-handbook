"""E1, Chapter 1, fig:soa-coats-keep-apart. Two drops of fat with coats of soap push each other away."""

from _e1 import page, water
from _e1_01 import STRUT
from _e1_tails import coat

from chb.figlib import figure

RADIUS, N = 1.15, 16


@figure("e1-01-coats-keep-apart", size=(4.77, 1.95), kind="drawing",
        alt="Two round drops of fat in water. Each has a coat of soap with blue heads and minus signs outside. Between them two arrows point away from "
            "each other, and the drops do not touch.")
def coats_keep_apart(c):
    page(c, 4.77, 1.95)
    water(c, 0.1, 0.1, 12.0, 4.85, skin=False)
    for x, way in ((3.2, -1), (8.9, 1)):
        out = coat(c, (x, 2.75), RADIUS, N, length=0.62, r=0.15, bend=12, start=90)
        c.arrow((6.05 + way * 0.15, 2.75), (6.05 + way * 1.1, 2.75), width=1.5)
        c.text((x, 0.75), STRUT + "a drop of fat")
    assert out < 1.5
    c.text((6.05, 3.35), STRUT + "minus and minus")
