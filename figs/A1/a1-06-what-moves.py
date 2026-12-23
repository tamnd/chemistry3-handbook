"""A1, Chapter 6, fig:act-what-moves. The third constant of citric acid as a quotient of concentrations and of activities."""

import numpy as np
from _a1_01 import places
from _a1_06 import CITRIC, PRODUCT, STRUT, THREE, W, davies, ion, page, panel, tint

from chb.figlib import FULL, figure


@figure("a1-06-what-moves", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three fields for no salt, 0.1 and 1.0 mol/L of salt, each with a larger crowd round an ion with three minus charges. Below, the constant of the concentrations goes "
            "6.40, 5.68, 5.34, and the constant of the activities stays at 6.40.")
def moves(c):
    page(c, FULL, 2.75)
    left, wide = 3.35, 3.3
    for k, (salt, n) in enumerate(((0.0, 0), (0.1, 6), (1.0, 24))):
        x0 = left + k * (wide + 0.05)
        x, y = x0 + wide / 2, 4.35
        panel(c, x0, 2.95, x0 + wide - 0.1, 5.8)
        c.text((x, 6.25), STRUT + ("no salt" if not salt else f"{salt:.1f} mol/L of salt"))
        if n:
            spots = places(n, lambda a, b, x=x, y=y: np.hypot(a - x, b - y) > 0.62, (x0 + 0.25, 3.2, x0 + wide - 0.35, 5.55), 0.42, 4 + k)
            spots.sort(key=lambda q, x=x, y=y: np.hypot(q[0] - x, q[1] - y))
            for j, (a, b) in enumerate(spots):
                ion(c, a, b, 1 if j % 2 == 0 else -1, 0.17, faint=True, width=0.6)
        ion(c, x, y, -3, 0.42, width=1.5)
        c.text((x, 2.05), f"{CITRIC[salt][2]:.2f}", color=THREE)
        c.text((x, 1.05), "6.40", color=PRODUCT)
    c.text((0.1, 4.35), STRUT + r"$\mathrm{Cit^{3-}}$ in its crowd", pos="right", gap=0)
    c.text((0.1, 2.05), STRUT + r"$\mathrm{p}K'$, concentrations", pos="right", color=THREE, gap=0)
    c.text((0.1, 1.05), STRUT + r"$\mathrm{p}K$, activities", pos="right", color=PRODUCT, gap=0)
    c.polygon([(left, 0.65), (W - 0.1, 0.65), (W - 0.1, 1.45), (left, 1.45)], fill=tint(PRODUCT, 0.9), color=None, layer=0)
    c.polygon([(left, 1.65), (W - 0.1, 1.65), (W - 0.1, 2.45), (left, 2.45)], fill=tint(THREE, 0.92), color=None, layer=0)
    c.text((left + 1.5 * wide, 0.27), STRUT + "one constant for every salt", color="mutedtext")
    assert davies(3, 0.1) < 0.12
