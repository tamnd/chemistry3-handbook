"""F3, Chapter 6, fig:prp-lab-three-views. A sheet of foil: what one sees, the layers of atoms, and the formula."""

from _f3_06 import MEAN, READ
from _f3_06_lab import MEAN_T, RHO, SHEETS

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

EDGE = (26.982 / RHO / 6.02214e23) ** (1 / 3)
assert f"{1e7 * EDGE:.3f} {MEAN_T * 1e-4 / EDGE / 1000:.0f} {1e4 * SHEETS[0][0] / RHO / 900:.2f}" == "0.255 59 15.23"


@figure("f3-06-lab-three-views", size=(FULL, 2.3), panels=3, cols=3, kind="three-views",
        alt="Three views. You see: a sheet of foil, 30 by 30 centimetres, and beside it a scale with 3.70 grams. The particles: a part of the foil with seven "
            "straight layers of atoms, and dots that say that the layers go on. The symbols: the thickness is the mass divided by density, width and length, "
            "15.2 micrometres.")
def lab_three_views(cs):
    see, parts, says = ch.three_views(*cs)
    see.polygon([(0.7, 4.2), (5.2, 4.2), (6.9, 7.6), (2.4, 7.6)], color=READ, width=1.0, fill=tint(READ, 0.8))
    see.text((2.9, 3.45), "30.0 cm")
    see.text((6.35, 5.6), "30.0 cm", pos="right", gap=0)
    see.polygon([(2.6, 0.7), (7.4, 0.7), (7.4, 2.4), (2.6, 2.4)], width=1.0, fill=tint("#1a1a1a", 0.92))
    see.text((5.0, 1.55), "3.70 g", color=MEAN)
    for j in range(7):
        for i in range(9):
            parts.circle((1.1 + 1.0 * i, 2.1 + 0.85 * j), 0.42, color=READ, width=0.7, fill=tint(READ, 0.6))
    for y in (0.7, 1.1, 7.9, 8.3):
        parts.point((4.9, y), r=0.9)
    says.label((5.0, 6.4), r"t = \frac{m}{\rho\,a\,b}", pos="center")
    says.text((5.0, 3.9), "= 15.2 µm", color=MEAN)
    says.text((5.0, 2.0), "59,000 atoms thick", color=READ)
