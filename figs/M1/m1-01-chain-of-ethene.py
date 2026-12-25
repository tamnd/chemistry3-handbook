"""M1, Chapter 1, fig:btl-chain-of-ethene. One chain with 24 carbon atoms, stretched and bent, from its bond lengths, angles and turns."""

import numpy as np
from _m1_01 import page, panel, words
from _m1_ethene import BENT, STRETCHED, chain, view

from chb.figlib import FULL, elements, figure

CM = 2.0                                                  # centimetres on the page for one nanometre


@figure("m1-01-chain-of-ethene", size=(FULL, 1.75), kind="molecule-3d",
        alt="The same chain of 24 carbon atoms twice. Left it is a straight zigzag, 2.9 nanometres long. Right it is bent into a loop, and its two ends are much closer.")
def two(c):
    page(c, FULL, 1.75)
    for x, turns, t in ((3.4, STRETCHED, "stretched"), (10.1, BENT, "after some turns")):
        panel(c, x - 3.25, 0.65, x + 3.25, 4.35, k=0.97)
        p = view(chain(turns)) * CM
        p[:, :2] += np.array([x, 2.5]) - (p[:, :2].min(axis=0) + p[:, :2].max(axis=0)) / 2
        order = sorted(range(24), key=lambda k: p[k][2])
        for k in order:                                    # the far atoms first
            for j in (k - 1, k + 1):
                if 0 <= j < 24 and p[j][2] <= p[k][2]:
                    c.segment(tuple(p[k][:2]), tuple(p[j][:2]), color="ink", width=1.6)
            elements.atom(c, tuple(p[k][:2]), "C", 0.125, "none")
        words(c, x, 0.3, f"{t}: {np.linalg.norm(p[0] - p[23]) / CM:.1f} nm from end to end")
