"""S13, Chapter 9, fig:mos-three-views-iodine. Iodine in a closed glass: the eye, the pairs of atoms, the signs."""

import random

from _s13_09 import NUMBER, PRINTED

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

VIOLET, SOLID = "#7E22CE", "#2E1A47"


@figure("s13-09-three-views-iodine", size=(FULL, 2.45), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you see: a closed flask with dark shiny crystals at the bottom and a violet vapour over them. What the particles do: pairs of iodine atoms, close together in rows below and far apart above. "
            "What the symbols say: I with 2 for the pair, the proton number 53, the mass 126.90.")
def views(cs):
    see, do, says = ch.three_views(*cs)
    glass = [(2.1, 0.9), (7.9, 0.9), (7.9, 6.3), (6.0, 7.4), (6.0, 8.2), (4.0, 8.2), (4.0, 7.4), (2.1, 6.3)]
    see.polygon(glass, fill=tint(VIOLET, 0.62), color="ink", width=1.4)
    see.rounded_rect(3.7, 8.0, 6.3, 8.6, 0.12, color="ink", width=1.0, fill="light")
    r = random.Random(4)
    for k in range(17):
        x, y = 2.55 + 0.29 * k, 1.12 + 0.75 * r.random() * (1 - abs(k - 8) / 11)
        w, h = 0.36 + 0.25 * r.random(), 0.2 + 0.2 * r.random()
        see.polygon([(x - w, y - h / 2), (x - 0.1, y + h), (x + w, y + h / 2), (x + 0.1, y - h / 2)], fill=SOLID, color="white", width=0.4)
    for j in range(3):
        for i in range(4):
            ch.molecule(do, (1.35 + 2.42 * i + (0.0 if j % 2 == 0 else 0.0), 0.75 + 0.98 * j), "I2", r=0.44, turn=0)
    for p, a in (((2.0, 5.2), 40), ((7.6, 4.9), 100), ((4.9, 6.6), 160), ((8.2, 7.7), 20), ((1.7, 7.8), 80)):
        ch.molecule(do, p, "I2", r=0.44, turn=a)
    says.label((5, 7.2), r"\mathrm{I_2}", pos="center", size="large")
    says.text((5, 5.9), "two atoms in a pair", pos="center")
    says.label((5, 3.9), rf"Z = {NUMBER['I']}", pos="center")
    says.label((5, 2.3), rf"\text{{mass }}{PRINTED['I']}\,\mathrm{{u}}", pos="center")
