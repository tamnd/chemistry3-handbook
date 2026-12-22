"""F4, Chapter 9, fig:grp-body-amide. Two amino acids joined by an amide."""

import numpy as np
from _f4_groups import KINDS, bent, groups, has, marked, page

from chb.figlib import FULL, figure, molecules

MOL = bent(has(molecules.structure("structures/glycylglycine.yaml"), "amine", "amide", "acid"), 30, -30, -90, 30, -30, 30, 90, -30)


@figure("f4-09-amide-in-the-body", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="The skeleton of two glycine blocks joined together. From left to right it has an amine with a green band, an "
            "amide with a violet band in the middle, and an acid with a red band.")
def amide_in_the_body(c):
    page(c, FULL, 1.95)
    d = marked(c, MOL, (6.73, 3.1), bond=1.05, r=0.26)
    for kind, atoms in groups(MOL):
        x = np.mean([d.atom(n)[0] for n in atoms])
        c.text((x, 1.05), rf"\strut {KINDS[kind].name}", color=KINDS[kind].colour)
    c.text((6.73, 0.4), r"\strut two blocks of a protein, and the amide that joins them", color="mutedtext")
