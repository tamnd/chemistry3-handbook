"""P5, Chapter 11, fig:pes-slide-the-photon. Three photons pay the same price, and the rest is motion."""

from _p5 import JUMP, LOST, SHAKE, STRUT, page, says, tint
from _p5_11 import PHOTON, PRICES

from chb.figlib import FULL, figure

PHOTONS = (17.0, PHOTON, 26.0)


@figure("p5-11-slide-the-photon", size=(FULL, 2.7), kind="energy-profile",
        alt="Three columns for photons of 17.00, 21.22 and 26.00 electronvolts. A dashed line at 15.58 crosses all three. The part below is the same price in "
            "each column. The part above is the motion: 1.42, 5.64 and 10.42 electronvolts.")
def slide(c):
    page(c, FULL, 2.7)
    y0, s, price = 0.75, 0.2, PRICES["X"]
    c.arrow((1.35, y0), (1.35, 6.75), width=1.0)
    for t in (0, 10, 20):
        c.segment((1.25, y0 + s * t), (1.35, y0 + s * t), width=0.8)
        c.text((1.25, y0 + s * t), f"{t}", pos="left", size="small", gap=2)
    c.text((1.5, 6.65), STRUT + "energy in eV", pos="right", color="mutedtext")
    c.segment((1.35, y0), (12.9, y0), width=1.0)
    cut = y0 + s * price
    for k, e in enumerate(PHOTONS):
        x, top = 2.7 + 3.35 * k, y0 + s * e
        c.arrow((x, y0), (x, top), color=JUMP, width=2.0)
        c.polygon([(x + 0.35, y0), (x + 1.15, y0), (x + 1.15, cut), (x + 0.35, cut)], fill=tint(SHAKE, 0.85), color=SHAKE, width=0.8)
        c.polygon([(x + 0.35, cut), (x + 1.15, cut), (x + 1.15, top), (x + 0.35, top)], fill=tint(LOST, 0.7), color=LOST, width=0.8)
        c.text((x + 1.2, (y0 + cut) / 2), "15.58", pos="right", color=SHAKE)
        c.text((x + 1.2, (cut + top) / 2 + (0.12 if k == 0 else 0)), f"{e - 15.58:.2f}", pos="right", color=LOST)
        c.text((x + 0.4, 0.38), STRUT + f"photon {e:.2f}", color=JUMP)
    c.segment((1.35, cut), (12.9, cut), width=0.9, dash="dashed")
    c.text((12.95, (y0 + cut) / 2 + 0.6), STRUT + "price", pos="left", color=SHAKE)
    c.text((12.95, cut + 0.75), STRUT + "motion", pos="left", color=LOST)
    says(c, 13.35, 6.55, "calculated from the first price of nitrogen")
