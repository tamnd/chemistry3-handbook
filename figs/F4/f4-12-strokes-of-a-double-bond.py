"""F4, Chapter 12, fig:smi-strokes. The two forms of but-2-ene, each with its line written on the drawing itself."""

import numpy as np
from _f4_12 import SHADE, line, molecules, page, skeleton, strokes, text, write

from chb.figlib import FULL, figure

E = molecules.structure("structures/2e-but-2-ene.yaml")
Z = molecules.structure("structures/2z-but-2-ene.yaml")
# The same forms as in the records, with the double bond level.
E.xy = [(-1.0, -0.866), (-0.5, 0.0), (0.5, 0.0), (1.0, 0.866)]
Z.xy = [(-1.0, -0.866), (-0.5, 0.0), (0.5, 0.0), (1.0, -0.866)]


@figure("f4-12-strokes-of-a-double-bond", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Two halves. Left the form E of but-2-ene: its line C, slash, C, equals, C, slash, C is written as steps, up, level, up, so that the last C is higher "
            "than the double bond and the first one lower, and the skeleton below is a zigzag. Right the form Z: up, level, down, so that both end carbons are "
            "lower, and the skeleton is a bowl upside down.")
def two_forms(c):
    page(c, FULL, 2.0)
    for x, mol, want, name in ((3.3, E, "C/C=C/C", r"\textit{E}: opposite sides"), (10.0, Z, "C/C=C\\C", r"\textit{Z}: the same side")):
        toks = strokes(mol, write(mol, [1, 2, 3, 4]), [(2, 3)])
        assert text(toks) == want
        y, at = 3.0 if mol is E else 3.3, x - 2.1
        pos = []
        for t in toks:
            if t.text in "/\\":
                rise = 0.75 if t.text == "/" else -0.75
                c.segment((at + 0.12, y + 0.2 * np.sign(rise)), (at + 0.58, y + rise - 0.2 * np.sign(rise)), color=SHADE["bond"], width=2.0)
                y, at = y + rise, at + 0.7
            elif t.text == "=":
                for d in (-0.07, 0.07):
                    c.segment((at + 0.1, y + d), (at + 0.6, y + d), color=SHADE["bond"], width=1.8)
                at += 0.7
            else:
                c.text((at, y), r"\smash{\texttt{C}}\vphantom{X}", size="Large", box=(0.3, 0.4))
                pos.append((at, y))
                at += 0.0
        assert (pos[3][1] > pos[2][1]) == (mol is E) and pos[0][1] < pos[1][1]
        skeleton(c, mol, (x + 1.95, 3.75), bond=0.85)
        line(c, x, 1.55, toks, pitch=0.4, size="Large", centre=True)
        c.text((x, 0.5), rf"\strut {name}", color="mutedtext")
    c.segment((6.65, 0.4), (6.65, 4.9), color="light", width=0.8)
