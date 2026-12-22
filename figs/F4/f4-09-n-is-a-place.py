"""F4, Chapter 9, fig:grp-n-place. The address N and the address 2 in two amides."""

from _f4_groups import KINDS, has, marked, page, ring
from _f4_tags import STRUT

from chb.figlib import FULL, figure, molecules

# in the first the CH3 on N is atom 6, in the second the CH3 on carbon 2 is atom 3
ROW = ((3.5, has(molecules.structure("structures/n-methylpropanamide.yaml"), "amide"), [6], r"\textit{N}-methylpropanamide", "the methyl group sits on the nitrogen"),
       (9.9, has(molecules.structure("structures/2-methylpropanamide.yaml"), "amide"), [3], "2-methylpropanamide", "the methyl group sits on carbon 2"))
assert ROW[0][1].formula == ROW[1][1].formula == "C4H9NO"


@figure("f4-09-n-is-a-place", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Two amides of the formula C4H9NO. In N-methylpropanamide a dashed circle marks the CH3 at the nitrogen. In "
            "2-methylpropanamide a dashed circle marks a CH3 at carbon 2 of the chain, and the nitrogen has two hydrogens.")
def n_is_a_place(c):
    page(c, FULL, 1.9)
    for x, mol, guest, name, note in ROW:
        d = marked(c, mol, (x, 3.15), bond=1.0, r=0.27)
        ring(c, d, guest, "#B45309", 0.36, 1.3, "dashed")
        c.text((x, 1.05), STRUT + name)
        c.text((x, 0.5), STRUT + note, size="footnotesize", color="mutedtext")
