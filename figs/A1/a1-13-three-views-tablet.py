"""A1, Chapter 13, fig:ubg-three-views. A tablet in a flask, molecules of vitamin C with iodine, and the chain on the paper."""

import numpy as np
from _a1_03 import tablet
from _a1_08 import STRAW, ce, flask, frame, iodine
from _a1_13 import SMALL, STRUT, W, page
from chb.figlib import FULL, figure, molecules

COLOURS = "real"
H = 2.75
C6 = molecules.structure("structures/ascorbic-acid.yaml")
assert C6.formula == "C6H8O6"
CHAIN = (("K2Cr2O7", "99.9954 % pure"), ("S2O3^2-", "0.20010 mol/L"), ("I2", "0.04994 mol/L"), ("C6H8O6", "496 mg"))


@figure("a1-13-three-views-tablet", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three views. What you see: a tablet at the bottom of a flask. What the particles do: two molecules of vitamin C, each beside one molecule of iodine. "
            "What the symbols say: a chain from potassium dichromate over thiosulfate and iodine to 496 mg of vitamin C.")
def views(c):
    page(c, FULL, H)
    for a, b, head, foot in ((0.1, 3.6, "What you see", "one tablet"), (3.8, 8.8, "What the particles do", "one iodine for each"),
                             (9.0, W - 0.1, "What the symbols say", "one number leads to the next")):
        frame(c, a, 0.85, b, 6.15, head, foot)
    flask(c, 1.85, 1.75, 2.1, 0.62, "#EDF4F7")
    tablet(c, 1.85, 2.12, 0.95)
    xy = np.asarray(C6.xy, float)
    bond = 0.56
    for y in (4.75, 2.25):
        at = np.array([5.55, y]) - bond * ((xy.min(0) + xy.max(0)) / 2 - xy[0])
        molecules.skeletal(c, C6, at=at, bond=bond)
        iodine(c, 7.95, y, 0.24, 0.6)
    c.text((7.95, 5.4), STRUT + "iodine", size=SMALL, color="mutedtext")
    c.text((7.75, 1.25), STRUT + "vitamin C", size=SMALL, color="mutedtext", pos="left")
    x, ys = (9.0 + W - 0.1) / 2, (5.6, 4.25, 2.9, 1.55)
    for k, ((f, words), y) in enumerate(zip(CHAIN, ys, strict=True)):
        c.text((x - 0.15, y), ce(f), pos="left")
        c.text((x + 0.05, y), STRUT + words.replace("%", r"\%"), pos="right", size=SMALL)
        if k:
            c.arrow((x - 0.95, ys[k - 1] - 0.32), (x - 0.95, y + 0.34), width=1.0)
    assert STRAW
