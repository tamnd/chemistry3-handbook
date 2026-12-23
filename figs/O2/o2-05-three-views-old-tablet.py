"""O2, Chapter 5, fig:acy-three-views. An old bottle with a smell, a water molecule at the C=O of an ester, and the equation."""
# left out on purpose: the names of the substances from which such an ester is made

import numpy as np
from _o2_05 import CENTRE, IN, OUT, PLACES, general, mark, page, panel, ring, tablets, words

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-05-three-views-old-tablet", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. Left, what you notice: an open bottle of tablets, and three wavy lines go up from it with the words smell of vinegar. Middle, what the molecules "
            "do: a water molecule stands above the C=O of an ester, and a straight grey dashed line shows its way to the carbon atom; the group OR at this carbon atom "
            "is marked. Right, what a chemist writes: CH3CO-OR and H2O give CH3CO-OH and HO-R.")
def three(c):
    page(c, FULL, H)
    xs = (0.05, 4.55, 9.05)
    for x, t in zip(xs, ("what you notice", "what the molecules do", "what a chemist writes"), strict=True):
        panel(c, x, 0.05, x + 4.35, 5.2)
        words(c, x + 2.18, 5.55, t)
    tablets(c, 1.6, 0.55)
    s = np.linspace(0, 1, 40)
    for k in (-1, 0, 1):
        c.path(np.stack([1.6 + 0.34 * k + 0.09 * np.sin(9 * s + k), 2.8 + 0.95 * s], axis=1), color="muted", width=1.0)
    words(c, 2.2, 4.4, "a smell of vinegar")
    d, at = general(c, "[CH3:1][C:2](=[O:3])[O:4][CH3:5]", PLACES, 5.35, 1.7, names={5: "R"}, letters=(1,), bond=0.9)
    mark(c, at(4), OUT)
    ring(c, at(2), CENTRE, 0.19)
    w, wa = general(c, "[OH2:1]", {1: (0, 0)}, 5.6, 3.85, pairs=(1,), h={1: "left"})
    mark(c, wa(1), IN)
    # a way in space, straight and grey: this is no curly arrow (reader's request)
    c.path([(wa(1)[0] + 0.08, wa(1)[1] - 0.42), (at(2)[0] - 0.12, at(2)[1] + 0.42)], color="muted", width=0.9, dash="dashed", arrow="->")
    words(c, 7.35, 4.55, "water comes in", IN)
    x = 9.05 + 2.18
    words(c, x, 3.95, r"$\mathrm{CH_3CO{-}OR\;+\;H_2O}$")
    c.path([(x, 3.45), (x, 2.35)], color="ink", width=0.9, arrow="->")
    words(c, x, 1.85, r"$\mathrm{CH_3CO{-}OH\;+\;HO{-}R}$")
    words(c, x, 0.75, "acetic acid, and the rest", "muted")
