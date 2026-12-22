"""F4, Chapter 10, fig:rin-parent. When the ring is the parent of a name, and when it is a branch."""

import numpy as np
from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import FILL

from _f4_ring import MARK, page, skeleton, straight, tint, turned

CASES = ((molecules.structure("structures/cyclohexanol.yaml"), 90, "cyclohexan-1-ol", "OH on the ring", "ring"),
         (molecules.structure("structures/2-phenylethanol.yaml"), None, "2-phenylethan-1-ol", "OH on the chain", "chain"),
         (molecules.structure("structures/1-phenylheptane.yaml"), None, "heptylbenzene", "no ending group", "ring"))
X = (2.0, 6.1, 10.6)


@figure("f4-10-ring-or-chain-parent", size=(FULL, 1.7), aspect="auto", kind="structure",
        alt="Three molecules with the parent on a coloured ground. Cyclohexan-1-ol: the OH is on the ring, and the ring is the parent. "
            "2-Phenylethan-1-ol: the OH is on the chain of two carbons, and the chain is the parent. Heptylbenzene: no group with an "
            "ending, and the ring is the parent although the chain has seven carbons.")
def ring_or_chain_parent(c):
    page(c, FULL, 1.7)
    for x, (mol, deg, name, why, parent) in zip(X, CASES, strict=True):
        d = skeleton(c, turned(mol, 0) if deg is None else straight(mol, 2, 1, deg), (x, 2.75), bond=0.6)
        ring = {i for r in mol.rings() for i in r}
        assert len(ring) == 6 and len(mol.atoms) - 6 in (1, 3, 7)
        if parent == "ring":
            c.circle(np.mean([d.at[i] for i in ring], axis=0), 0.9, n=60, fill=tint(MARK, 0.85), color=None, layer=FILL)
        else:
            on = [d.at[i] for i in range(len(mol.atoms)) if i not in ring and mol.atoms[i].symbol == "C"]
            for p, q in zip(on, [*on[1:], on[-1]], strict=True):
                c.segment(p, q, color=tint(MARK, 0.8), width=17, layer=FILL)
                c.circle(p, 0.3, n=40, fill=tint(MARK, 0.8), color=None, layer=FILL)
        c.text((x, 1.0), rf"\strut \textbf{{{name}}}", color=MARK)
        c.text((x, 0.45), rf"\strut {why}: the {parent}", color="mutedtext")


