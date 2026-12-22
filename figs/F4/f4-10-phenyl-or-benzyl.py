"""F4, Chapter 10, fig:rin-phenyl. Phenyl acetate and benzyl acetate: six carbons or seven in the branch."""

import numpy as np
from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import FILL

from _f4_ring import COUNT, MARK, page, skeleton, tint

PHENYL = molecules.structure("structures/phenyl-acetate.yaml")
BENZYL = molecules.structure("structures/benzyl-acetate.yaml")


def branch(mol):
    """The carbons on the far side of the oxygen atom with two bonds, by index."""
    o = next(i for i, a in enumerate(mol.atoms) if a.symbol == "O" and len(mol._near(i)) == 2)
    start = max(mol._near(o))
    seen, todo = {o, start}, [start]
    while todo:
        for j in mol._near(todo.pop()):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return sorted(seen - {o})


@figure("f4-10-phenyl-or-benzyl", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Two esters of acetic acid. Phenyl acetate: the oxygen atom is bonded to the ring itself, and the branch has six carbons. Benzyl "
            "acetate: a CH2 stands between the oxygen atom and the ring, and the branch has seven carbons.")
def phenyl_or_benzyl(c):
    page(c, FULL, 2.0)
    for x, mol, name, colour, what in ((3.2, PHENYL, "phenyl", MARK, "6 carbons: the ring"), (10.0, BENZYL, "benzyl", COUNT, "7 carbons: the ring and one more")):
        d = skeleton(c, mol, (x, 3.1), bond=0.78)
        on = branch(mol)
        assert len(on) == int(what[0]) and all(mol.atoms[i].symbol == "C" for i in on)
        ring = next(iter(mol.rings()))
        c.circle(np.mean([d.at[i] for i in ring], axis=0), 1.02, n=60, fill=tint(colour, 0.82), color=None, layer=FILL)
        for i in set(on) - set(ring):
            j = next(k for k in mol._near(i) if k in ring)
            c.segment(d.at[i], d.at[j], color=tint(colour, 0.82), width=17, layer=FILL)
            c.circle(d.at[i], 0.3, n=40, fill=tint(colour, 0.82), color=None, layer=FILL)
        c.text((x, 1.0), rf"\strut \textbf{{{name}}} acetate", color=colour)
        c.text((x, 0.45), rf"\strut {what}", color="mutedtext")
