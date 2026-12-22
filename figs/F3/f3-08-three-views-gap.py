"""F3, Chapter 8, fig:two-three-views-gap. One gap in three views: the globe, the particles, the symbols."""

import random

from _f3_08 import AIR, GAP, GLOBE_GAP, M_AIR, M_MADE, MADE, OTHER, globe, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f3-08-three-views-gap", size=(FULL, 2.4), panels=3, cols=3, kind="three-views",
        alt="Three pictures of one gap. What you see: a glass globe with the masses 2.29947 and 2.31011 grams. What the "
            "particles do: about a hundred molecules of nitrogen as pairs of balls, and one single larger atom of argon. What "
            "the symbols say: the two means, the gap of 0.0106 grams and its uncertainty of 0.0005 grams.")
def three_views_gap(cs):
    see, crowd, says = ch.three_views(*cs)
    globe(see, 5.0, 5.7, 1.9, tint(AIR, 0.82))
    see.text((5.0, 2.55), f"compounds: {M_MADE:.5f} g", pos="center", color=MADE)
    see.text((5.0, 1.45), f"air: {M_AIR:.5f} g", pos="center", color=AIR)
    rng = random.Random(8)
    step, n = 0.92, 0
    for i in range(10):
        for j in range(10):
            x, y = 0.86 + step * i + rng.uniform(-0.12, 0.12), 0.8 + 0.83 * j + rng.uniform(-0.12, 0.12)
            if (i, j) == (6, 5):
                crowd.circle((x, y), 0.33, color="ink", width=0.7, fill=OTHER)
                continue
            dx, dy = rng.choice(((0.14, 0.0), (0.0, 0.14), (0.1, 0.1), (0.1, -0.1)))
            for s in (-1, 1):
                crowd.circle((x + s * dx, y + s * dy), 0.19, color="ink", width=0.35, fill=tint(AIR, 0.35))
            n += 1
    assert n == 99
    says.label((5.0, 8.0), rf"\bar{{x}}_1 = {M_MADE:.5f}\ \mathrm{{g}}", pos="center", color=MADE)
    says.label((5.0, 6.6), rf"\bar{{x}}_2 = {M_AIR:.5f}\ \mathrm{{g}}", pos="center", color=AIR)
    says.label((5.0, 4.8), rf"\bar{{x}}_2 - \bar{{x}}_1 = {GLOBE_GAP:.4f}\ \mathrm{{g}}", pos="center", color=GAP)
    says.label((5.0, 3.4), r"u = 0.0005\ \mathrm{g}", pos="center", color=GAP)
    says.label((5.0, 2.0), r"t = 22", pos="center", color=GAP)
