"""E1, Chapter 7, fig:bak-no-gas-in-the-tin. Dry grains beside each other, and the same ions in water, as a model."""

import math

from _e1_07 import ACID, BASE, SHAPES, STARCH, swim

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import chem as ch

H = 2.75


def grain(c, p, r, colour, seed):
    """A grain with corners, and rows of dots for the ions in their places."""
    n = 9
    pts = [(p[0] + r * (0.88 + 0.12 * math.cos(seed + 3 * k)) * math.cos(2 * math.pi * k / n + seed),
            p[1] + r * (0.88 + 0.12 * math.cos(seed + 3 * k)) * math.sin(2 * math.pi * k / n + seed)) for k in range(n)]
    c.path(pts, closed=True, color=colour, width=1.0, fill=tint(colour, 0.86), layer=FILL)
    step = 0.23
    m = int(r / step) + 1
    for i in range(-m, m + 1):
        for j in range(-m, m + 1):
            x, y = step * (i + 0.5 * (j % 2)), 0.866 * step * j
            if math.hypot(x, y) < 0.72 * r:
                c.circle((p[0] + x, p[1] + y), 0.05, n=16, color=colour, fill=colour if (i + j) % 2 else "white", width=0.5)


@figure("e1-07-no-gas-in-the-tin", size=(FULL, H), panels=2, kind="particles",
        alt="Two boxes. Dry: grains of baking soda, of a dry acid and of starch lie beside each other, and the ions sit in rows. In water: sodium ions, "
            "hydrogencarbonate ions and hydrogen ions swim, and two molecules of carbon dioxide are there.")
def no_gas(dry, wet):
    for c in (dry, wet):
        c.view(0, 6.6, 0, 6.9)
        c.rounded_rect(0.1, 1.15, 6.5, 6.1, 0.05, color="muted", width=0.8)
    dry.text((3.3, 6.5), "in the tin: dry")
    wet.text((3.3, 6.5), "in the bowl: wet")
    for p, r, colour, s in (((1.5, 4.8), 1.0, BASE, 1), ((3.65, 4.85), 1.0, ACID, 2), ((5.5, 4.6), 0.85, STARCH, 3), ((1.25, 2.6), 0.95, STARCH, 4),
                            ((3.25, 2.75), 0.95, BASE, 5), ((5.3, 2.6), 1.0, ACID, 6)):
        grain(dry, p, r, colour, s)
    for x, name, colour in ((0.2, "baking soda", BASE), (3.0, "dry acid", ACID), (5.0, "starch", STARCH)):
        dry.circle((x + 0.1, 0.55), 0.1, color=colour, fill=tint(colour, 0.5), width=0.8)
        dry.text((x + 0.25, 0.55), name, pos="right", gap=2)
    swim(wet, (0.1, 1.15, 6.5, 6.1), {"HCO3-": 3, "Na+": 4, "H+": 3, "CO2": 2, "H2O": 2}, r=0.3, seed=11, gap=0.2)
    for x, s in ((0.5, "HCO3-"), (2.35, "Na+"), (3.75, "H+"), (5.2, "CO2")):
        ch.molecule(wet, (x, 0.55), s, r=0.15 if s != "HCO3-" else 0.14, shapes=SHAPES)
        wet.label((x + (0.25 if s in ("Na+", "H+") else 0.32), 0.55), ch.tex(s), pos="right", gap=2)
