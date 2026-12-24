"""P7, Chapter 1, fig:mob-ion-with-its-water. Lithium and potassium with the water that they hold."""

import math

from _p7 import CATION, STRUT, page, tint
from _p7_numbers import E_CHARGE, F

from chb.figlib import BACK, MARK, figure
from chb.figlib import elements as el

COLOURS = "real"
CRYSTAL = {"Li": 76, "K": 138}                       # pm, refs/wikipediaionicradius2026
LAMBDA = {"Li": 38.6, "K": 74.5}
DRAG = {k: 1e12 * E_CHARGE / (6 * math.pi * 0.890e-3 * v * 1e-4 / F) for k, v in LAMBDA.items()}
assert {k: round(v) for k, v in DRAG.items()} == {"Li": 239, "K": 124}


def water(c, x, y, away, k):
    """A flat molecule of water with its oxygen at (x, y); the two hydrogens point along the angle away."""
    for side in (-1, 1):
        a = away + side * math.radians(52)
        c.circle((x + k * 96 * math.cos(a), y + k * 96 * math.sin(a)), k * 50, width=0.6, fill="white", layer=MARK)
    c.circle((x, y), k * 75, width=0.6, fill=tint(el.colour("O"), 0.2), layer=MARK)


@figure("p7-01-ion-with-its-water", size=(5.05, 2.7), kind="particles",
        alt="Left a small lithium ion with four molecules of water close around it, the oxygen toward the ion. A dashed circle "
            "with the drag radius of 239 picometres goes through these molecules. Right a larger potassium ion with four "
            "molecules of water that lie farther from its middle. Its dashed circle of 124 picometres is smaller than the ion.")
def ion_water(c):
    page(c, 5.05, 2.7)
    k = 0.0062                                       # cm for one pm
    y = 3.95
    for x, name, n in ((3.2, "Li", 4), (9.6, "K", 4)):
        r = CRYSTAL[name]
        c.circle((x, y), k * r, color=CATION, width=1.0, fill=tint(CATION, 0.75), layer=BACK)
        c.label((x, y), r"\mathrm{" + name + "^+}", pos="center")
        for j in range(n):
            a = 2 * math.pi * j / n + math.pi / 4
            d = r + 85
            water(c, x + k * d * math.cos(a), y + k * d * math.sin(a), a, k)
        c.circle((x, y), k * DRAG[name], width=1.1, dash="dashed", layer=MARK)
        c.text((x, 1.0), STRUT + f"in a crystal {r} pm")
        c.text((x, 0.5), STRUT + f"by the drag {DRAG[name]:.0f} pm")
    c.segment((5.85, 6.35), (5.85 + 200 * k, 6.35), width=1.2)
    c.text((5.85 + 100 * k, 6.27), STRUT + "200 pm", pos="below", gap=0)
