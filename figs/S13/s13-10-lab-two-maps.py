"""S13, Chapter 10, fig:tre-lab-two-maps. The first price against the radius for the 26 elements of the data lab, with the curve of a constant product."""

from _s13 import page
from _s13_10 import PRICE, RADIUS, ROWS, Z

from chb.figlib import FULL, figure

NAMES = [s for r in ROWS.values() for s in r if 3 <= Z[s] <= 20 or 31 <= Z[s] <= 38]
MEAN = sum(RADIUS[s] * PRICE[s] for s in NAMES) / len(NAMES)
assert len(NAMES) == 26 and round(MEAN, -1) == 1040
FAR = sorted(NAMES, key=lambda s: -abs(RADIUS[s] * PRICE[s] - MEAN))[:3]
assert FAR == ["Ar", "Kr", "Br"]
WHERE = {"Li": "below", "Na": "below", "K": "below", "Rb": "below", "Be": "left", "B": "left", "C": "left", "N": "left", "O": "left", "F": "left", "Ne": "right", "Al": "left", "Ga": "right", "Si": "left", "Ge": "right",
         "P": "above", "S": "below", "Cl": "left", "Ar": "right", "Se": "right", "As": "above", "Br": "right", "Kr": "right"}


@figure("s13-10-lab-two-maps", size=(FULL, 3.3), kind="graph",
        alt="A graph. Upright: the first price from 0 to 23 eV. To the right: the radius from 0 to 230 pm. The 26 points fall along a curve, from neon and fluorine at the upper "
            "left to potassium and rubidium at the lower right. Argon, krypton and bromine are open circles well above the curve.")
def maps(c):
    page(c, FULL, 3.3)
    x0, y0, kx, ky = 1.2, 1.15, 11.6 / 230, 6.6 / 23

    def at(r, p):
        return x0 + kx * r, y0 + ky * p

    c.arrow((x0, y0), (x0, 8.1), color="ink", width=0.9)
    c.arrow((x0, y0), (13.1, y0), color="ink", width=0.9)
    for r in range(0, 201, 50):
        c.segment(at(r, 0), (at(r, 0)[0], y0 - 0.1), color="ink", width=0.7)
        c.label((at(r, 0)[0], y0 - 0.35), str(r), pos="center", size="footnotesize", tick=True)
    for p in (5, 10, 15, 20):
        c.segment(at(0, p), (x0 - 0.1, at(0, p)[1]), color="ink", width=0.7)
        c.label((x0 - 0.2, at(0, p)[1]), str(p), pos="left", size="footnotesize", tick=True)
    c.text((x0 + 0.25, 7.95), "first price (eV)", pos="right")
    c.text((13.1, 0.35), "radius (pm)", pos="left")
    c.path([at(r, 1040 / r) for r in range(47, 229, 3)], color="#B3471B", width=1.1, smooth=True)
    c.text(at(195, 9.0), "radius × price = 1040", pos="center", color="#B3471B")
    for s in NAMES:
        x, y = at(RADIUS[s], PRICE[s])
        c.circle((x, y), 0.1 if s in FAR else 0.075, color="#1D4ED8", fill="white" if s in FAR else "#1D4ED8", width=1.2)
        c.label((x, y), rf"\mathrm{{{s}}}", pos=WHERE.get(s, "above"), size="footnotesize", gap=3)
