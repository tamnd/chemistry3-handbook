"""F7, Chapter 2, fig:knd-drawer. The forty models of P1, Chapter 11, in a drawer, sorted by colour, with their numbers."""

import numpy as np
from _f7 import page
from _f7_02 import BOXES, DRAWER, read, show

from chb.figlib import FULL, figure

WOOD, EDGE, FELT = "#E7D3B1", "#8B6B3E", "#F6F4EF"
VIEW = {"C6H6": (12, 38), "H2O": (0, 0), "H2S": (0, 0), "H2Se": (0, 0), "SO2": (0, 0), "O3": (0, 0), "NO2": (0, 0), "SO3": (10, 55), "BF3": (10, 55), "H2CO": (0, 0), "XeF4": (20, 35)}


@figure("f7-02-opening-drawer-of-models", size=(FULL, 3.0), kind="drawing",
        alt="An open drawer from above with forty small models of molecules in ten columns and four rows. The ones with red balls lie at the left, those with green balls in the middle, and the others at the right. Each model has a small number from 1 to 40.")
def drawer(c):
    page(c, FULL, 3.0)
    c.rounded_rect(0.1, 0.55, 13.36, 7.5, 0.15, color=EDGE, fill=WOOD, width=1.2)
    c.rounded_rect(0.4, 0.85, 13.06, 7.2, 0.08, color=EDGE, fill=FELT, width=0.9)
    c.rounded_rect(5.5, 0.12, 7.96, 0.42, 0.14, color=EDGE, fill="#C9CCD1", width=1.0)
    files = {formula: file for *_, molecules in BOXES for file, formula in molecules}
    dx, dy = 12.66 / 10, 6.35 / 4
    for k, formula in enumerate(DRAWER):
        x, y = 0.4 + dx * (k // 4 + 0.5), 7.2 - dy * (k % 4 + 0.5)
        turn, tilt = VIEW.get(formula, (38 if formula in ("CO2", "CS2", "COS", "N2O", "C2H2", "HCN", "XeF2", "BeCl2") else 26, 16))
        model = read(files[formula])
        wide = float(np.linalg.norm(model[1], axis=1).max()) + 0.35
        show(c, model, (turn, tilt, min(0.42, 0.6 / wide), (x, y + 0.12)))
        c.label((x - 0.4, y - 0.6), str(k + 1), pos="center", color="muted", tick=True)
