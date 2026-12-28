"""T4, Chapter 12, Section 3. What the body makes from methanol."""

import math

from _t4_12 import ENERGY, FULL, GREY, arrow, figure, mol, page, panel, words

H = 2.1


@figure("t4-12-poison-in-the-body", size=(FULL, H), kind="drawing",
        alt="A row of three molecules with arrows: methanol, then formaldehyde, then formic acid. A frame around them says: in the liver. A last arrow leads to two boxes: cells cannot use oxygen, and the nerve of the eye suffers first.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.55, 8.9, 5.2, "in the liver", "#B45309", 0.93)
    for x, gas, name, r in ((1.45, "CH3OH", "methanol", 0.36), (4.45, "CH2O", "formaldehyde", 0.36), (7.5, "HCOOH", "formic acid", 0.36)):
        mol(c, x, 3.1, gas, r)
        words(c, x, 1.45, name, colour=ENERGY if gas == "HCOOH" else "ink")
    arrow(c, [(2.6, 3.1), (3.5, 3.1)], colour="ink", width=1.6)
    arrow(c, [(5.45, 3.1), (6.4, 3.1)], colour="ink", width=1.6)
    words(c, 5.9, 3.5, "fast")
    arrow(c, [(8.6, 3.1), (9.75, 3.1)], colour=ENERGY, width=2.0)
    panel(c, 9.85, 0.55, 13.35, 5.2, "in the cells", ENERGY, 0.93)
    words(c, 11.6, 3.7, ["the last step", "of breathing", "is blocked"])
    lid = [(10.7 + 1.8 * k / 24, 0.52 * math.sin(math.pi * k / 24)) for k in range(25)]
    c.path([(x, 1.75 + d) for x, d in lid] + [(x, 1.75 - d) for x, d in reversed(lid)], closed=True, color="ink", width=1.4, fill="#ffffff")
    c.circle((11.6, 1.75), 0.27, color="ink", width=1.0, fill="#1864AB")
    c.circle((11.6, 1.75), 0.11, color="ink", width=1.0, fill="#1F2328")
    words(c, 11.6, 0.9, "the eye first", colour=GREY)
