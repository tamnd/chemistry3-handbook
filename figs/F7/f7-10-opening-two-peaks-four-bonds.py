"""F7, Chapter 10, fig:cmb-opening. Four equal bonds of methane, and the two prices of its outer electrons."""

import numpy as np
from _f7_10 import DARK, SHADE, page

from chb.figlib import FULL, figure, models, molecules

PRICE = {14.5: 6, 23.0: 2}                                                       # refs/marie2024: eV and electrons


@figure("f7-10-opening-two-peaks-four-bonds", size=(FULL, 2.7), kind="graph",
        alt="At the left methane, with four equal bonds in space. At the right a graph of the number of electrons over the price of one electron in electronvolts. A large hill stands at 14.5 and is marked six electrons. A small hill stands at 23.0 and is marked two electrons.")
def opening(c):
    page(c, FULL, 2.7)
    models.molecule(c, molecules.structure("structures/methane.yaml"), 20, 12, scale=1.35, at=(2.6, 3.7))
    c.text((2.6, 0.75), "four equal bonds")
    x0, x1, y0 = 6.2, 13.1, 1.5

    def at(e):
        return x0 + (e - 10) / 17 * (x1 - x0)

    e = np.linspace(10.2, 26.8, 240)
    f = sum(n * np.exp(-(((e - p) / 0.95) ** 2)) for p, n in PRICE.items())
    c.path([(at(e[0]), y0), *[(at(a), y0 + 0.62 * b) for a, b in zip(e, f, strict=True)], (at(e[-1]), y0)], closed=True, color=None, fill=SHADE)
    c.path([(at(a), y0 + 0.62 * b) for a, b in zip(e, f, strict=True)], color=DARK, width=1.6)
    c.arrow((x0, y0), (x1 + 0.15, y0), width=1.0)
    for t in (10, 15, 20, 25):
        c.segment((at(t), y0), (at(t), y0 - 0.12), width=0.9)
        c.text((at(t), y0 - 0.35), str(t), size="small")
    for p, n in PRICE.items():
        c.text((at(p), y0 + 0.62 * n + 0.7), f"{p:.1f} eV")
        c.text((at(p), y0 + 0.62 * n + 0.28), f"{n} electrons")
    c.text(((x0 + x1) / 2, 0.55), "price of one electron, in eV")
