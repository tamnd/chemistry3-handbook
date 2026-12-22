"""F4, Chapter 9, fig:grp-acid-carbon. Carbon 1 of a chain and carbon 1 of a ring."""

import numpy as np
from _f4_chain import numbers
from _f4_groups import MARK, bent, ending, has, marked, page

from chb.figlib import FULL, figure, molecules

CHAIN = bent(has(molecules.structure("structures/butanoic-acid.yaml"), "acid"), 30, -30, 30, 90, -30)
RING = has(molecules.structure("structures/benzoic-acid.yaml"), "acid")
GROUP = (1, 2, 3)


@figure("f4-09-count-the-acid-carbon", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="On the left butanoic acid with the numbers 1 to 4 at its carbons; the group has number 1. On the "
            "right benzoic acid with the numbers 1 to 6 at the carbons of the ring; number 1 is the carbon that holds the "
            "group, and the carbon of the group has no number.")
def count_the_acid_carbon(c):
    page(c, FULL, 1.9)
    d = marked(c, CHAIN, (3.3, 2.75), bond=0.95, r=0.25)
    numbers(c, d, [4, 3, 2, 1], MARK)
    ending(c, (3.3, 1.0), "butanoic acid", "oic acid", "acid")
    c.text((3.3, 0.45), r"\strut the group has number 1", color="mutedtext")
    d = marked(c, RING, (9.9, 2.95), bond=0.9, r=0.25)
    ring = [n for n in range(1, 10) if RING.atoms[n - 1].symbol == "C" and len(RING.neighbours(n)) < 4 and n not in GROUP]
    mid = np.mean([d.atom(n) for n in ring], axis=0)
    for k, n in enumerate(ring, 1):
        p = d.atom(n)
        c.text(tuple(mid + 0.55 * (p - mid)), rf"\textbf{{{k}}}", color=MARK, size="footnotesize")
    c.text((9.9, 1.0), r"\strut benzoic acid")
    c.text((9.9, 0.45), r"\strut only the ring is counted", color="mutedtext")
