"""F4, Chapter 9, fig:grp-salicylic. Salicylic acid with the right winner and with the wrong one."""

import numpy as np
from _f4_groups import KINDS, cross, hook, marked, page, has

from chb.figlib import FULL, figure, molecules

# atoms: 1 O of the C=O, 2 its C, 3 O, 4 to 9 the ring, 10 the O of the OH
MOL = has(molecules.structure("structures/salicylic-acid.yaml"), "acid", "alcohol")
RING, ACID, OH = (4, 5, 6, 7, 8, 9), 4, 9


@figure("f4-09-salicylic-winner", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Salicylic acid twice. On the left the ring is numbered from the carbon with the acid group, the OH is at carbon "
            "2, and the name 2-hydroxybenzoic acid has a hook. On the right the ring is numbered from the carbon with the OH, "
            "as if the OH had won, and the name 2-carboxyphenol has a cross.")
def salicylic_winner(c):
    page(c, FULL, 2.3)
    for x, first, words, mark in ((3.5, ACID, "2-hydroxybenzoic acid", hook), (9.9, OH, "2-carboxyphenol", cross)):
        d = marked(c, MOL, (x, 3.5), bond=0.95, r=0.26)
        k = RING.index(first)
        turn = [RING[(k + n) % 6] for n in range(6)]
        if turn[1] not in (ACID, OH):
            turn = [RING[(k - n) % 6] for n in range(6)]
        mid = np.mean([d.atom(n) for n in RING], axis=0)
        for i, n in enumerate(turn, 1):
            c.text(tuple(mid + 0.6 * (d.atom(n) - mid)), rf"\textbf{{{i}}}", color="#0F6868", size="footnotesize")
        c.text((x, 1.05), rf"\strut {words}")
        mark(c, x - 2.15, 1.05)
    c.text((3.5, 0.45), r"\strut the acid has the ending and the number 1", size="footnotesize", color=KINDS["acid"].colour)
    c.text((9.9, 0.45), r"\strut the OH stands lower on the ladder", size="footnotesize", color=KINDS["alcohol"].colour)
