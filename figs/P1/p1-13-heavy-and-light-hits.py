"""P1, Chapter 13, fig:gas-heavy-and-light-hits. The hits of helium and of carbon dioxide on one wall: number times push."""

import math

import numpy as np
from _p1_13 import AIR, PUSH
from _p1_13_speed import MASS

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RATIO = MASS["CO2"] / MASS["He"]
F = math.sqrt(RATIO)
assert round(RATIO, 1) == 11.0 and round(F, 2) == 3.32
FEW = 12
MANY = round(FEW * F)                    # 40 hits of helium for 12 of carbon dioxide
assert MANY == 40


def times(n, seed):
    """n hits in one unit of time, with no order but no two on one place."""
    return (np.arange(n) + 0.5 + np.random.default_rng(seed).uniform(-0.42, 0.42, n)) / n


@figure("p1-13-heavy-and-light-hits", size=(FULL, 2.3), panels=2, kind="drawing",
        alt="Two lists of hits in the same time. For helium 40 short marks, for carbon dioxide 12 marks that are 3.32 times "
            "as tall. The heights of all marks together are the same.")
def heavy_and_light_hits(*panels):
    cases = (("helium: many soft hits", MANY, 1.0, AIR, 3), ("carbon dioxide: few hard hits", FEW, F, PUSH, 5))
    for c, (words, n, push, colour, seed) in zip(panels, cases, strict=True):
        c.aspect = "auto"
        f = ph.Frame(c, (0, 1), (0, 4), box=(0, 0, 7.4, 3.4))
        f.axes(r"\text{time}", r"\text{push of one hit}", "", "", xticks=(), yticks=(0, 1, 2, 3), grid=False)
        for t in times(n, seed):
            c.segment(f(t, 0), f(t, push), color=colour, width=1.1 if n > 20 else 2.0)
        c.caption = words
        c.text(f(1.0, 3.95), f"{n} hits", pos="left", color=colour, gap=2)
