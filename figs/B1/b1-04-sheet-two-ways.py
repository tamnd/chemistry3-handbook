"""B1, Chapter 4, fig:pep-sheet. Two strands in opposite directions and two in the same direction, with their hydrogen bonds."""

import numpy as np
from _b1 import STRUT, page
from _b1_04 import STRAND, dots, paper
from chb.figlib import FULL, figure


@figure("b1-04-sheet-two-ways", size=(FULL, 2.6), kind="structure",
        alt="Left, two chains one above the other that run in opposite directions. Residues that face each other share two straight dotted lines, from N-H to C=O and "
            "from C=O to N-H, and the next residues share none. Right, two chains that run in the same direction. Here the dotted lines lean, and "
            "one residue is bound to two residues of its neighbour. A dark arrow beside each chain shows its direction.")
def draw(c):
    page(c, FULL, 2.6)
    b, low, high = 0.63, 1.75, 4.05
    dx = b * 0.8660254
    for x, same in ((0.35, False), (7.05, True)):
        under = paper(c, [""] * 4, x, low, b=b, up=True, ends=False, thick=1.5)
        over = paper(c, [""] * 4, x if same else x + 11 * dx, high, b=b, up=True, left=not same, ends=False, thick=1.5)
        pairs = [((under, i, a), (over, j, d)) for i in range(1, 5) for j in range(1, 5) for a, d in ("OH", "HO")
                 if (under[i, a][1] > low + b / 2) and (over[j, d][1] < high) and abs(under[i, a][0] - over[j, d][0]) < (1.2 if same else 0.2) * dx]
        assert len(pairs) == 3 if same else len(pairs) == 4, len(pairs)
        for (p, i, a), (q, j, d) in pairs:
            dots(c, p[i, a], q[j, d], start=0.17)
        end = x + 11 * dx
        for y, back in ((low - 1.05, False), (high + 1.35, not same)):
            u, v = (end - 0.4, x + 0.4) if back else (x + 0.4, end - 0.4)
            c.arrow((u, y), (v, y), color=STRAND, width=2.6)
        c.text((x + 5.5 * dx, 0.25), STRUT + ("in the same direction" if same else "in opposite directions"), color="mutedtext")
    assert np.isclose(dx, 0.5456, atol=1e-3)
