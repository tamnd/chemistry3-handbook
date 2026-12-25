"""B2, Chapter 7, fig:cit-ester-thioester. The lone pair of oxygen helps the C=O well, and the pair of sulfur helps it badly."""

import numpy as np

from _b2_07 import FULL, RIGHT, SULFUR, bend, figure, lines, mol, page, say

H = 2.2


@figure("b2-07-ester-and-thioester", size=(FULL, H), kind="structure",
        alt="Two structures side by side. Left methyl ethanoate, an ester, with a lone pair at the oxygen atom in the chain and a thick curved arrow from it to the bond to the C=O. Right the same molecule with sulfur in this place, written with CoA at its end; the lobe of the pair is larger, and the curved arrow is thin and dashed.")
def draw(c):
    page(c, FULL, H)
    for k, (name, x, ink, title) in enumerate((("methyl-ethanoate", 3.2, RIGHT, "ester"), ("s-methyl-ethanethioate", 10.0, SULFUR, "thioester"))):
        d = mol(c, name, x, 3.2, bond=1.0, coa=5 if k else None)
        s, q = d.atom(4), d.atom(2)
        down = np.array((0.0, -1.0 if d.atom(1)[1] < q[1] else 1.0))
        r = (0.3, 0.46)[k]
        p = s + down * (0.24 + r)
        c.circle(tuple(p), r, fill=("#CCE5E3", "#F5E6C4")[k], color=ink, width=0.9)
        for t in (-1, 1):
            c.circle((p[0] + 0.1 * t, p[1]), 0.05, fill=ink, color=ink)
        mid = (s + q) / 2 + down * 0.1
        bend(c, (p[0] - r, p[1]), (mid[0] - 0.12, mid[1] - 0.05), 0.35, ink, (2.4, 1.0)[k], ("solid", "dashed")[k])
        say(c, x, 5.1, title)
        lines(c, x, 0.95, [("The pair fits well.", "The C=O is calm."), ("The pair is too large and far out.", "The C=O stays hungry.")][k], color=ink)
    c.segment((6.73, 0.5), (6.73, 5.0), color="#D5D9DE", width=0.8)
