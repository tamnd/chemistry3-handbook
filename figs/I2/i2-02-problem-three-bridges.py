"""I2, Chapter 2, fig:lig-three-bridges. Two cobalt ions with three hydroxide ions between them: two perfect octahedra that share a face."""

import math

from _i2_02 import HUE, page, space

from chb.figlib import FULL, figure

D = 191
HIGH, WIDE = D / math.sqrt(3), D * math.sqrt(2 / 3)
METAL_HUE = "#475569"


def parts():
    atoms = [((s * HIGH, 0, 0), "Co", METAL_HUE, 0.4) for s in (-1, 1)]
    ring = [(WIDE * math.cos(math.radians(a)), WIDE * math.sin(math.radians(a))) for a in (90, 210, 330)]
    atoms += [((0, y, z), "OH", HUE["O"], 0.36) for y, z in ring]
    atoms += [((s * 2 * HIGH, -y, -z), "NH3", HUE["N"], 0.38) for s in (-1, 1) for y, z in ring]
    sticks = [(i, j, HUE["O"] if atoms[j][1] == "OH" else "ink") for i in (0, 1) for j in range(2, 11) if abs(math.dist(atoms[i][0], atoms[j][0]) - D) < 1]
    return atoms, sticks


@figure("i2-02-problem-three-bridges", size=(FULL, 2.5), aspect="auto", kind="molecule-3d",
        alt="Two cobalt ions side by side. Between them stand three hydroxide ions, and each is joined to both cobalt ions. On its outer side each cobalt has "
            "three ammonia molecules.")
def problem_three_bridges(c):
    page(c, FULL, 2.5)
    atoms, sticks = parts()
    assert len(sticks) == 12
    space(c, (6.73, 3.15), atoms, sticks, -9, 10, 0.0128)
