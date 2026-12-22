"""F4, Chapter 9, fig:grp-four-esters. Four esters with their smells, each cut into its two sides."""

import numpy as np
from _f4_groups import GREY, KINDS, glow, groups, has, page, skeleton

from chb.figlib import FULL, figure, molecules

FOUR = ((has(molecules.structure("structures/ethyl-butanoate.yaml"), "ester"), "ethyl butanoate", "pineapple"),
        (has(molecules.structure("structures/3-methylbutyl-ethanoate.yaml"), "ester"), "3-methylbutyl ethanoate", "banana"),
        (has(molecules.structure("structures/methyl-salicylate.yaml"), "ester", "alcohol"), "methyl salicylate", "wintergreen"),
        (has(molecules.structure("structures/ethyl-acetate.yaml"), "ester"), "ethyl ethanoate", "fruity, like a brandy"))


@figure("f4-09-four-fruits", size=(FULL, 3.05), aspect="auto", kind="structure",
        alt="Four skeletons in two rows. Ethyl butanoate smells of pineapple, 3-methylbutyl ethanoate of banana, methyl "
            "salicylate of wintergreen, and ethyl ethanoate smells fruity. In each the side with the C=O has a coloured band "
            "and the other side a grey band.")
def four_fruits(c):
    page(c, FULL, 3.05)
    for k, (mol, name, smell) in enumerate(FOUR):
        x, y = 3.4 + 6.7 * (k % 2), 5.85 - 3.85 * (k // 2)
        c.text((x, y + 1.5), rf"\strut {smell}", color=KINDS["ester"].colour)
        d = skeleton(c, mol, (x, y), 0.72)
        (_, atoms), = [g for g in groups(mol) if g[0] == "ester"]
        carbon, middle = atoms[0], atoms[2]
        start = next(n for n in mol.neighbours(middle) if n != carbon)
        rest, todo = set(), [start]
        while todo:
            n = todo.pop()
            rest.add(n)
            todo += [m for m in mol.neighbours(n) if m != middle and m not in rest]
        glow(c, d, [n for n in range(1, len(mol.atoms) + 1) if n not in rest], KINDS["ester"].colour, 0.19, 0.8)
        glow(c, d, sorted(rest), GREY, 0.19, 0.8)
        p, q = d.atom(middle), d.atom(start)
        m, v = (p + q) / 2, (q - p) / np.hypot(*(q - p))
        n = np.array([-v[1], v[0]])
        c.segment(tuple(m + 0.4 * n), tuple(m - 0.4 * n), color="#BE123C", width=1.3, dash="dashed")
        c.text((x, y - 1.5), rf"\strut {name}")
