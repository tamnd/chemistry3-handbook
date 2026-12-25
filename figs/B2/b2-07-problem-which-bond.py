"""B2, Chapter 7, fig:cit-problem-bond. Four ions whose C-C bonds have letters."""

import numpy as np

from _b2_07 import FULL, LABEL, figure, mol, page, say

H = 2.9
IONS = (("3-oxobutanoate", ((2, 4), (4, 5))), ("oxaloacetate", ((2, 4), (4, 6), (6, 7))), ("2-oxoglutarate", ((8, 6), (6, 5), (5, 4), (4, 2))),
        ("3-hydroxybutanoate", ((2, 4), (4, 5))))


@figure("b2-07-problem-which-bond", size=(FULL, H), kind="structure",
        alt="Four ions with letters at their C-C bonds, from the left. One: CH3, C=O, bond a, CH2, bond b, carboxylate. Two: carboxylate, bond a, C=O, bond b, CH2, bond c, carboxylate. Three: carboxylate, bond a, C=O, bond b, CH2, bond c, CH2, bond d, carboxylate. Four: CH3, CH with OH, bond a, CH2, bond b, carboxylate.")
def draw(c):
    page(c, FULL, H)
    for k, (name, bonds) in enumerate(IONS):
        x, y = 3.6 + 6.6 * (k % 2), 5.6 - 3.6 * (k // 2)
        d = mol(c, name, x, y, bond=0.95)
        say(c, x - 3.1, y, f"{k + 1}")
        for t, (m, n) in zip("abcd", bonds, strict=False):
            a, b = d.atom(m), d.atom(n)
            v = np.array([-(b - a)[1], (b - a)[0]]) / 0.95
            p = (a + b) / 2 + 0.24 * v
            far = min(np.linalg.norm(p - d.atom(j)) for j in range(1, len(d.at) + 1) if j not in (m, n))
            q = (a + b) / 2 - 0.24 * v
            if min(np.linalg.norm(q - d.atom(j)) for j in range(1, len(d.at) + 1) if j not in (m, n)) > far:
                p = q
            say(c, *p, rf"\textit{{{t}}}", color=LABEL)
