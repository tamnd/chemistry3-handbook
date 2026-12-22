"""P2, Chapter 2, fig:sol-drop-sizes. The largest drop that the surface carries, for two liquids and two tips."""

import math

from _p2_02 import tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

# weight of the drop = length of the rim times surface tension: the PubChem records of water (962) and ethanol (702), at 25 °C, in N/m
CASES = (("water", 0.07197, 997.0, 4.0), ("water", 0.07197, 997.0, 2.0), ("ethanol", 0.02197, 785.0, 4.0))
G = 9.81


def drop(gamma, rho, wide):
    """Volume in microlitres and diameter in millimetres."""
    v = math.pi * wide * 1e-3 * gamma / (G * rho)
    return v * 1e9, 2e3 * (3 * v / (4 * math.pi)) ** (1 / 3)


SIZES = [drop(*case[1:]) for case in CASES]
assert [round(v) for v, _ in SIZES] == [92, 46, 36]


@figure("p2-02-drop-sizes", size=(FULL, 2.15), panels=3, kind="drawing",
        alt="Three drops under the tips of pipettes, to one scale. Water from a tip 4 millimetres wide makes the largest "
            "drop, water from a tip of 2 millimetres a drop of half that volume, and ethanol from the wide tip the "
            "smallest.")
def drop_sizes(*panels):
    for c, (name, _, _, wide), (v, d) in zip(panels, CASES, SIZES, strict=True):
        r = wide / 2
        colour = "#5B8DB8" if name == "water" else "#8A8F3C"
        c.path([(-r, 9.6), (-r, 7.0), (r, 7.0), (r, 9.6)], color=None, closed=True, fill=tint(colour, 0.7))
        for s in (-1, 1):
            c.segment((s * r, 9.6), (s * r, 7.0), width=1.4)
        c.circle((0, 6.0 - d / 2), d / 2, color="ink", width=0.6, fill=tint(colour, 0.7))
        c.text((0, -0.7), f"{name}, tip {wide:.0f} mm wide")
        c.text((0, -2.0), f"{v:.0f} µL")
        c.view(-7.5, 7.5, -2.6, 9.8)
