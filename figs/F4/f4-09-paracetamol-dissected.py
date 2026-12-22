"""F4, Chapter 9, fig:grp-paracetamol. Paracetamol with the parts of its name in colour."""

import numpy as np
from _f4_groups import KINDS, MARK, glow, has, page, ring, skeleton
from _f4_tags import STRUT, tag

from chb.figlib import FULL, figure, molecules

# atoms: 1 CH3, 2 C and 3 O of the C=O, 4 N, 5 to 8, 10 and 11 the ring, 9 the O of the OH
MOL = has(molecules.structure("structures/paracetamol.yaml"), "amide", "alcohol")
RING = [5, 6, 7, 8, 10, 11]


@figure("f4-09-paracetamol-dissected", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="The skeleton of paracetamol over its name N-(4-hydroxyphenyl)acetamide. The chain with the C=O and the nitrogen "
            "has a violet band for acetamide, the ring a green band for phenyl, and the OH a blue band for 4-hydroxy. A "
            "dashed circle round the nitrogen belongs to the letter N of the name.")
def paracetamol_dissected(c):
    page(c, FULL, 2.3)
    d = skeleton(c, MOL, (6.73, 3.75), 0.98)
    glow(c, d, [1, 2, 3, 4], KINDS["amide"].colour, 0.27)
    glow(c, d, RING, MARK, 0.24, 0.8)
    glow(c, d, [9], KINDS["alcohol"].colour, 0.27)
    ring(c, d, [4], "#475569", 0.42, 1.2, "dashed")
    mid = np.mean([d.atom(n) for n in RING], axis=0)
    for k, n in ((1, 5), (4, 8)):
        c.text(tuple(mid + 0.6 * (d.atom(n) - mid)), rf"\textbf{{{k}}}", color=MARK, size="footnotesize")
    y = 0.85
    x = tag(c, 2.3, y, r"\textit{N}-", 0.9, "#475569", note="where")
    x = tag(c, x, y, "(4-hydroxy", 2.4, KINDS["alcohol"].colour, note="OH at 4")
    x = tag(c, x, y, "phenyl)", 1.8, MARK, note="a ring")
    tag(c, x, y, "acetamide", 3.6, KINDS["amide"].colour, note="two carbons, C=O and N")
