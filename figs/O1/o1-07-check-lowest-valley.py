"""O1, Chapter 7, fig:hil-check-lowest-valley. Four cations: primary, secondary, tertiary and benzyl."""

from _o1_07 import page

from _o1 import put
from chb.figlib import FULL, figure, molecules

ROWS = (("a", "propyl-cation"), ("b", "1-methylcyclohexyl-cation"), ("c", "butan-2-yl-cation"), ("d", "benzyl-cation"))


@figure("o1-07-check-lowest-valley", size=(FULL, 1.4), kind="structure",
        alt="Four skeletal formulas with a plus. a: a chain of three carbon atoms with the charge at the end. b: a ring of six with a methyl group, the charge at the carbon atom "
            "that carries it. c: a chain of four with the charge at the second atom. d: a benzene ring with the charge at the carbon atom beside it.")
def four(c):
    page(c, FULL, 1.4)
    for n, (name, record) in enumerate(ROWS):
        mol = molecules.structure(f"structures/{record}.yaml")
        c.text((0.15 + 3.3 * n, 2.2), name, pos="center")
        put(c, lambda cc, p, m=mol: molecules.skeletal(cc, m, p, bond=0.9), 0.45 + 3.3 * n, 1.75)
