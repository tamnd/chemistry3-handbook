"""O3, Chapter 5, fig:hid-common-ion-in-the-flask. One cation, a few chlorides, much solvent, and two ways."""

from _o3 import GREY, IN, OUT, STRUT, tint
from _o3_05 import cation, leaver, page, spread

from chb.figlib import FULL, figure


@figure("o3-05-common-ion-in-the-flask", size=(FULL, 2.35), kind="particles",
        alt="In the middle a cation R plus. On its left four chloride ions and an arrow back to R-Cl. On its right many small solvent molecules and an arrow on to the product.")
def views(c):
    page(c, FULL, 2.35)
    c.rounded_rect(0.2, 1.35, 13.26, 5.0, 0.12, color=GREY, width=0.8, fill=tint(IN, 0.95))
    cation(c, 6.73, 3.2, 0.46)
    ions = [(1.15, 4.3), (3.6, 4.35), (2.5, 3.2), (4.75, 2.1), (1.2, 1.95)]
    for x, y in ions:
        leaver(c, x, y, r=0.36)
    drops = spread(34, (0.5, 1.6, 12.96, 4.75), 0.62, seed=11, avoid=[*[(x + d, y) for x, y in ions for d in (-0.25, 0.25)], (6.4, 3.2), (6.73, 3.2), (7.0, 3.2), (6.73, 3.6), (6.73, 2.8)])
    for x, y in drops:
        c.circle((x, y), 0.13, fill=tint(GREY, 0.75), color=GREY, width=0.7)
    c.arrow((5.4, 0.95), (2.0, 0.95), color=OUT, width=1.6)
    c.arrow((8.0, 0.95), (11.4, 0.95), color=IN, width=1.6)
    c.text((3.7, 0.5), STRUT + "with a chloride: home to RCl", color=OUT)
    c.text((9.7, 0.5), STRUT + "with the solvent: on to the product", color=IN)
    leaver(c, 0.55, 5.45, words="", r=0.16)
    c.text((0.8, 5.45), STRUT + "chloride", pos="right", gap=0)
    c.circle((3.2, 5.45), 0.13, fill=tint(GREY, 0.75), color=GREY, width=0.7)
    c.text((3.45, 5.45), STRUT + "solvent, far more than drawn", pos="right", gap=0)
