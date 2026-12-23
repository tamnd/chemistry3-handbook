"""B1, Chapter 1, fig:cel-ladder. How many of each molecule the model bacterium has, on a scale of powers of ten."""

import math

from _b1 import DNA, LIPID, PROTEIN, REST, RNA, STRUT, page
from _b1_01 import COUNT, WET
from _b1_numbers import CELL, DRY, NA, copies

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

DRY_G = CELL["mass"] * 1e-12 * (1 - CELL["water"])
ROWS = [("water", COUNT["water"], "23 billion", WET), ("ions of potassium", copies(0.200, 0.9e-15), "110 million", REST),
        ("glutamate", copies(0.100, 0.9e-15), "54 million", REST), ("lipids", DRY_G * DRY["lipid"] / 750 * NA, "24 million", LIPID),
        ("proteins", COUNT["protein"], "3.0 million", PROTEIN), ("ribosomes", 0.85 * DRY_G * DRY["RNA"] / (2.7e6 * 2 / 3) * NA, "17,000", RNA),
        ("DNA", DRY_G * DRY["DNA"] / 2.9e9 * NA, "about 2", DNA)]
SAID = [2.3e10, 1.1e8, 5.4e7, 2.4e7, 3.0e6, 1.7e4, 2]
for (_, n, _, _), said in zip(ROWS, SAID, strict=True):
    assert abs(n / said - 1) < 0.08, (n, said)
X0, STEP = 3.35, 0.74                                 # the place of 1, and cm for a factor of ten


@figure("b1-01-count-ladder", size=(FULL, 2.45), kind="graph",
        alt="Seven rows with a dot on a scale of powers of ten: water 23 billion, ions of potassium 110 million, glutamate 54 million, lipids 24 million, proteins 3.0 million, ribosomes 17,000, DNA about 2.")
def f(c):
    page(c, FULL, 2.45)
    low, high = 1.0, 6.0
    for k in range(0, 12):
        x = X0 + STEP * k
        c.segment((x, low), (x, high), color="light", width=0.6, layer=BACK)
        if k % 2 == 0:
            c.label((x, low), rf"10^{{{k}}}" if k else "1", pos="below", tick=True)
    c.segment((X0, low), (X0 + 11 * STEP, low), width=0.8)
    for k, (words, n, said, colour) in enumerate(ROWS):
        y, x = high - 0.38 - 0.7 * k, X0 + STEP * math.log10(n)
        c.segment((X0, y), (x, y), color=colour, width=1.0, dash="dotted")
        c.circle((x, y), 0.12, fill=colour, color=None)
        c.text((X0 - 0.2, y), STRUT + words, pos="left", gap=0)
        c.text((x + 0.22, y), STRUT + said, pos="right", gap=0, halo=True)
    c.text((X0 + 5.5 * STEP, 0.25), STRUT + "molecules in one cell", color="mutedtext")
