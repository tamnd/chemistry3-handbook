"""F4, Chapter 10, fig:rin-both. Toluene and methylbenzene over one drawing."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import COUNT, MARK, molecule, page, tint, upright
from _f4_tags import tag

MOL = molecules.structure("structures/toluene.yaml")
RING = (2, 3, 4, 5, 6, 7)


@figure("f4-10-two-names-both-fine", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="In the middle the drawing of a benzene ring with a methyl group. On the left the name methylbenzene, cut into methyl, for the "
            "CH3 group, and benzene, for the ring: it tells how to draw the molecule. On the right the name toluene on a label: it is short, "
            "it is on the tin, and it has to be looked up.")
def two_names_both_fine(c):
    page(c, FULL, 1.75)
    molecule(c, upright(MOL, 1, 2), (6.73, 1.95), bond=0.8, around=RING, highlight=(1,))
    x = tag(c, 0.55, 2.3, "methyl", 1.6, MARK, note=r"\strut $\mathrm{CH_3}$")
    tag(c, x, 2.3, "benzene", 1.8, COUNT, note=r"\strut the ring")
    c.arrow((4.1, 2.6), (5.55, 2.3), color="muted")
    c.text((2.25, 0.8), r"\strut tells you how to draw it", color="mutedtext")
    c.rounded_rect(9.9, 2.2, 12.5, 3.05, 0.08, fill=tint("#64748B", 0.85), color="#475569", width=0.9)
    c.text((11.2, 2.625), r"\strut \textbf{toluene}")
    c.arrow((9.75, 2.6), (7.95, 2.3), color="muted")
    c.text((11.2, 1.72), r"\strut from Tolú", color="mutedtext")
    c.text((11.2, 0.8), r"\strut short, and on the tin", color="mutedtext")
