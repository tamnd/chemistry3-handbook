"""F4, Chapter 12, fig:smi-read. The three layers of the InChI of ethanol, each with the part of the drawing that it gives."""

import numpy as np
from _f4_12 import COUNT, MARK, PLUS, molecules, mono, numbered, page, parts, tint

from chb.figlib import FULL, figure

ETHANOL = molecules.structure("structures/ethanol.yaml")
INCHI = "InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3"
NUM = numbered(INCHI, ETHANOL)
LAYERS = parts(INCHI)
STEPS = ((LAYERS["f"], "the atoms and their numbers", COUNT), ("c" + LAYERS["c"], "who is joined to whom", MARK),
         ("h" + LAYERS["h"], "hydrogens on 3, on 2 and on 1", PLUS))


@figure("f4-12-inchi-read-ethanol", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="The InChI of ethanol cut into three layers. The formula C2H6O gives three discs, carbon 1, carbon 2 and oxygen 3. The layer c1-2-3 adds "
            "the bonds from 1 to 2 and from 2 to 3. The layer h3H,2H2,1H3 adds one hydrogen at atom 3, two at atom 2 and three at atom 1.")
def read_ethanol(c):
    page(c, FULL, 2.0)
    order = sorted(NUM, key=NUM.get)
    for k, (words, note, colour) in enumerate(STEPS):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.05, 4.1, x + 2.05, 4.75, 0.08, fill=tint(colour, 0.84), color=colour, width=0.9)
        c.text((x, 4.425), mono(words))
        c.text((x, 0.4), rf"\strut {note}", color=colour)
        at = [np.array([x - 1.15 + 1.15 * i, 2.2 + (0.32 if i % 2 else 0)]) for i in range(3)]
        if k >= 1:
            for p, q in zip(at, at[1:], strict=False):
                c.segment(p, q, color=MARK if k == 1 else "#64748B", width=2.2 if k == 1 else 1.3)
        if k == 2:
            for i, turns in enumerate(((180, 100, 255), (60, 120), (-5,))):
                assert ETHANOL.atoms[order[i] - 1].h == len(turns)
                for g in turns:
                    d = np.array([np.cos(np.radians(g)), np.sin(np.radians(g))])
                    c.segment(at[i], at[i] + 0.55 * d, color=PLUS, width=1.1)
                    c.circle(at[i] + 0.68 * d, 0.17, n=36, fill=tint(PLUS, 0.88), color=PLUS, width=0.8)
                    c.text(at[i] + 0.68 * d, "H", color=PLUS, size="scriptsize")
        for i, a in enumerate(order):
            c.circle(at[i], 0.26, n=48, fill="white", color=COUNT if k == 0 else "ink", width=1.1)
            c.text(at[i], ETHANOL.atoms[a - 1].symbol)
            c.text(at[i] + np.array([0.0, -0.46]) + (np.array([0.27, 0.03]) if k == 2 and i == 0 else 0), str(NUM[a]), color=COUNT, size="footnotesize")
        if k:
            c.arrow((x - 2.42, 4.425), (x - 2.1, 4.425), color="muted", width=1.0)
