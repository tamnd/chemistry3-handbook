"""F4, Chapter 9, fig:grp-aspirin. Aspirin with the parts of its name in colour."""

import numpy as np
from _f4_groups import COUNT, KINDS, MARK, glow, has, page, skeleton
from _f4_tags import tag

from chb.figlib import FULL, figure, molecules

# atoms: 1 CH3, 2 C and 3 O of the C=O, 4 the O between, 5 to 10 the ring, 11 to 13 the acid
MOL = has(molecules.structure("structures/aspirin.yaml"), "acid", "ester")
RING = [5, 6, 7, 8, 9, 10]


@figure("f4-09-aspirin-dissected", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="The skeleton of aspirin over its name 2-(acetyloxy)benzoic acid. The CH3 with its C=O has a yellow band for "
            "acetyl, the oxygen between has a violet band for oxy, the ring a green band and the acid group a red band for "
            "benzoic acid. In the ring the numbers 1 and 2 stand at the carbons with the acid and with the oxygen.")
def aspirin_dissected(c):
    page(c, FULL, 2.6)
    d = skeleton(c, MOL, (6.73, 4.15), 0.98)
    glow(c, d, [1, 2, 3], COUNT, 0.27)
    glow(c, d, [4], "#7C3AED", 0.27, 0.6)
    glow(c, d, RING, MARK, 0.24, 0.8)
    glow(c, d, [11, 12, 13], KINDS["acid"].colour, 0.27)
    mid = np.mean([d.atom(n) for n in RING], axis=0)
    for k, n in ((1, 10), (2, 5)):
        c.text(tuple(mid + 0.6 * (d.atom(n) - mid)), rf"\textbf{{{k}}}", color=MARK, size="footnotesize")
    y = 0.85
    x = tag(c, 1.75, y, "2-", 1.4, "#475569", note="where")
    x = tag(c, x, y, "(acetyl", 2.4, COUNT, note="CH$_3$ and C=O")
    x = tag(c, x, y, "oxy)", 1.9, "#7C3AED", note="an O between")
    x = tag(c, x, y, "benzo", 1.8, MARK, note="the ring")
    tag(c, x, y, "ic acid", 2.4, KINDS["acid"].colour, note="the winner")
