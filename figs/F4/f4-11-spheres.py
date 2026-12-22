"""F4, Chapter 11, fig:han-spheres. The atoms of L-cysteine on circles round the centre."""

import numpy as np
from _f4_11 import SMILES, disc, note, of_groups, page, ranked, sphere, tint

from chb.figlib import WIDE, figure

COLOURS = "real"
NAMES = ("NH2", "CH2SH", "COOH", "H")
WHERE = {0: 90, 1: 180, 2: 0, 3: 270}


@figure("f4-11-spheres", size=(WIDE, 2.5), aspect="auto", kind="drawing",
        alt="A carbon atom in the middle of two circles. On the first circle are N above, C at the left, C at the right and H below. On the "
            "second circle are H and H behind the nitrogen, S, H and H behind the left carbon, and O, O and a copy of O behind the right one.")
def spheres(c):
    page(c, WIDE, 2.5)
    o = np.array([5.4, 3.1])
    c.circle(o, 2.4, fill=tint("accent", 0.93), color="muted", width=0.8, dash="dashed")
    c.circle(o, 1.3, fill=tint("accent", 0.82), color="muted", width=0.8, dash="dashed")
    four = ranked(of_groups(*(SMILES[k] for k in NAMES)), 1)
    assert [x.symbol for x in four] == ["N", "C", "C", "H"]

    def at(a, r):
        return o + r * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])

    for k, node in enumerate(four):
        p = at(WHERE[k], 1.3)
        c.segment(o, p, width=1.2)
        three = sphere(node, 1)[0]
        for m, s in enumerate(three):
            q = at(WHERE[k] + 32 * (m - (len(three) - 1) / 2), 2.4)
            c.segment(p, q, width=1.1, color="muted" if s.copy else "ink", dash="dashed" if s.copy else "solid")
            disc(c, q, s.symbol, s.copy)
        disc(c, p, node.symbol)
    disc(c, o, "C", r=0.26)
    for x, y, words, q in ((1.2, 5.3, "sphere 2", at(142, 2.42)), (1.2, 4.4, "sphere 1", at(135, 1.32)), (8.55, 5.75, "the centre", o + (0.2, 0.2))):
        note(c, (x, y), words)
        c.segment((x + (0.75 if x < 5 else -0.85), y), tuple(q), color="muted", width=0.6)
