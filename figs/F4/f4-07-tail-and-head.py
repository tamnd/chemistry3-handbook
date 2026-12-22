"""F4, Chapter 7, fig:arr-tail-and-head. A close look at the two ends of a curved arrow, right and wrong."""

import numpy as np

from _f4_arrows import INK, WRONG, bent, put
from _f4_tags import cross, hook, page

from chb.figlib import FULL, figure, molecules

H = 1.8


@figure("f4-07-tail-and-head", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three times ammonia and a proton. Right: the arrow starts at the lone pair and ends at the proton. Wrong: "
            "the arrow starts at a hydrogen atom of ammonia, where no pair stands by itself. Wrong: the arrow ends in empty space.")
def tail_and_head(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/ammonia-and-proton.yaml")
    for i, words in enumerate(("from pair to new place", "no pair at the tail", "no atom at the head")):
        x, y = 0.2 + 4.45 * i, 2.7
        d, at = put(c, m, 1, x, y, bond=1.25, arrows=False)
        n, h = at(2), at(5)
        pair = max(d.pairs[m.states[0].index[2]], key=lambda p: p[0])
        if i == 0:
            bent(c, pair + [0.08, 0.03], h - [0.24, -0.02], 0.4, INK, width=1.1)
        elif i == 1:
            bent(c, at(1) + [0.2, 0.05], h + [-0.12, 0.28], 0.35, WRONG, width=1.1)
        else:
            bent(c, pair + [0.08, -0.03], np.array([h[0] - 0.55, 1.25]), 0.35, WRONG, width=1.1)
        (hook if i == 0 else cross)(c, x + 0.25, 0.5)
        c.text((x + 0.6, 0.5), words, pos="right", gap=0, color=INK if i == 0 else WRONG)
