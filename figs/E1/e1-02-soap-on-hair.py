"""E1, Chapter 2, fig:hai-soap-on-hair. Soap in hard water: scum forms and stays in the steps of the scales."""

from _e1 import ion, page, surfactant, water
from _e1_01 import SCUM
from _e1_02 import STRUT, ground

from chb.figlib import FULL, figure


@figure("e1-02-soap-on-hair", size=(FULL, 2.0), kind="particles",
        alt="The surface of a hair in hard water. On the left single soap ions and calcium ions. In the middle a calcium ion that holds two soap ions. On the "
            "right grey crumbs of scum lie in the steps between the scales.")
def soap_on_hair(c):
    page(c, FULL, 2.0)
    water(c, 0.15, 0.7, 13.3, 4.9, skin=False)
    ground(c, 0.15, 13.3, 0.75, 1.5, step=1.3, lift=0.26, plate=0.2)
    for p, a in (((1.0, 4.2), 330), ((2.4, 2.8), 15), ((0.6, 2.5), 350), ((3.2, 4.4), 350)):
        surfactant(c, p, a, length=0.95, r=0.17, bend=14)
    for p in ((2.75, 3.75), (0.8, 3.35), (4.4, 2.5)):
        ion(c, p, r"\mathrm{Ca^{2+}}", 0.3)
    for q in ((6.9, 3.6),):
        ion(c, q, r"\mathrm{Ca^{2+}}", 0.32)
        for s in (1, -1):
            surfactant(c, (q[0] + 0.5 * s, q[1]), 90 - 90 * s, length=1.0, r=0.17, bend=10 * s)
    c.arrow((4.6, 3.6), (5.15, 3.6), width=1.2)
    c.arrow((8.7, 3.45), (9.5, 2.75), width=1.2)
    for k in range(1, 10):                                                              # crumbs in each step
        x = 0.15 + 1.3 * k
        for j, (dx, dy, r) in enumerate(((0.13, 0.1, 0.12), (0.33, 0.14, 0.1), (0.2, 0.28, 0.1), (0.5, 0.15, 0.08), (0.06, 0.27, 0.09))):
            if x > 6 or j < 2:
                c.circle((x + dx, 1.5 + dy + 0.05 * dx), r, color="#5F5B52", width=0.5, fill=SCUM)
    c.text((2.2, 0.35), STRUT + "soap and calcium")
    c.text((6.9, 0.35), STRUT + "scum, a solid")
    c.text((11.2, 0.35), STRUT + "it stays in the steps")
