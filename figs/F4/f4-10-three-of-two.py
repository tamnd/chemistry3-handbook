"""F4, Chapter 10, fig:rin-three-of-two. The three xylenes with the steps from one methyl group to the other."""

import itertools

import numpy as np
from chb.figlib import FULL, figure, molecules

from _f4_ring import COUNT, MARK, PLUS, locants, molecule, page, straight

ORTHO = molecules.structure("structures/1-2-xylene.yaml")
META = molecules.structure("structures/1-3-xylene.yaml")
PARA = molecules.structure("structures/1-4-xylene.yaml")
# the record, the atoms of the way from one methyl group to the other, the word, the locants, the turn
ROWS = ((ORTHO, (2, 7), "ortho", "1,2", 2.55, COUNT), (META, (2, 8, 6), "meta", "1,3", 6.73, MARK), (PARA, (2, 3, 4, 5), "para", "1,4", 10.91, PLUS))


@figure("f4-10-three-of-two", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Three hexagons with two methyl groups each. Ortho: the groups are on neighbouring corners, numbers 1 and 2, one step apart. "
            "Meta: numbers 1 and 3, two steps. Para: opposite corners, numbers 1 and 4, three steps.")
def three_of_two(c):
    page(c, FULL, 2.2)
    for mol, way, word, numbers, x, colour in ROWS:
        ring = [n + 1 for n in max(mol.rings(), key=len)]
        turned = straight(mol, 1, 2, -90)               # the first methyl group on top
        if turned.xy[way[1] - 1][0] < turned.xy[way[0] - 1][0]:
            turned = straight(mol, 1, 2, -90, flip=True)
        d = molecule(c, turned, (x, 3.05), bond=0.85, around=ring)
        assert all(b - 1 in mol._near(a - 1) for a, b in itertools.pairwise(way))
        mid = np.array([x, 3.05])
        for k, (a, b) in enumerate(itertools.pairwise(way), 1):
            p, q = d.atom(a), d.atom(b)
            c.segment(p, q, color=colour, width=2.6)
            m = (p + q) / 2
            c.label(m + 0.32 * (m - mid) / np.hypot(*(m - mid)), rf"\mathbf{{{k}}}", pos="center", color=colour, size="footnotesize")
        locants(c, d, {way[0]: "1", way[-1]: str(len(way))}, colour="ink", inside=0.4)
        steps = len(way) - 1
        c.text((x, 0.95), rf"\strut \textbf{{{word}}}, {numbers}", color=colour)
        c.text((x, 0.42), rf"\strut {steps} step{'s' if steps > 1 else ''}", color="mutedtext")
