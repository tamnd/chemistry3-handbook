"""P1, Chapter 2, fig:mol-burn-and-weigh. A crumb is burned in oxygen, and two small tubes catch the water and the carbon
dioxide."""

import math

from _p1_02 import BURNED

from chb.figlib import FULL, figure, tint

GLASS = tint("ink", 0.96)


def flame(c, x, y, h):
    """A drop with its point up: the width goes to zero at both ends, and the widest place is low."""
    up = [k / 24 for k in range(25)]
    side = [0.62 * h * math.sqrt(t) * (1 - t) ** 1.3 for t in up]
    c.path([(x - w, y + h * t) for w, t in zip(side, up)] + [(x + w, y + h * t) for w, t in zip(side[::-1], up[::-1])],
           closed=True, fill=tint("#B45309", 0.55), color="#B45309", width=0.7)


@figure("p1-02-burn-and-weigh", size=(FULL, 2.2), kind="apparatus",
        alt="From left to right: oxygen flows into a wide glass tube with a small boat, which holds 4.600 mg of crystals "
            "over a flame. The gas goes on through a narrow tube with a salt that holds water and gains 1.97 mg, and "
            "through a second one with a mixture that holds carbon dioxide and gains 6.865 mg.")
def burn_and_weigh(c):
    y = 0.0
    c.arrow((-1.5, y), (-0.25, y), width=1.2)
    c.text((-0.9, 0.42), "oxygen")
    c.rounded_rect(0, -0.6, 5.0, 0.6, 0.1, fill=GLASS, width=1.0)
    c.path([(1.6, -0.1), (1.75, -0.45), (3.05, -0.45), (3.2, -0.1)], width=1.2)
    c.path([(1.85, -0.25), (2.15, 0.02), (2.45, -0.02), (2.75, 0.03), (2.95, -0.25)], closed=True, fill="white", width=0.7)
    flame(c, 2.4, -1.75, 1.0)
    c.text((2.4, 1.0), f"crystals, {BURNED['sample']:.3f} mg")
    c.text((2.4, -2.1), "heat")
    for x, name, gain, inside in ((6.1, "holds water", f"+ {BURNED['H2O']:.2f} mg", 0.86),
                                  (9.3, "holds", f"+ {BURNED['CO2']:.3f} mg", 0.62)):
        c.segment((x - 1.1, 0.08), (x, 0.08), width=0.9)
        c.segment((x - 1.1, -0.08), (x, -0.08), width=0.9)
        c.rounded_rect(x, -0.34, x + 2.1, 0.34, 0.08, fill=tint("ink", inside), width=1.0)
        if name == "holds":
            c.label((x + 1.05, 0.78), "\\text{holds}\\ \\mathrm{CO_2}", pos="center")
        else:
            c.text((x + 1.05, 0.78), name)
        c.text((x + 1.05, -0.78), gain)
    c.arrow((11.4, 0), (12.5, 0), width=1.2)
