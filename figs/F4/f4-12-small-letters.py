"""F4, Chapter 12, fig:smi-small. Cyclohexane and benzene with all their hydrogens, and their lines in large and small letters."""

from _f4_12 import line, molecules, page, text, write
from _f4_skel import whole

from chb import molecule as mole
from chb.figlib import FULL, figure

CYCLO = molecules.structure("structures/cyclohexane.yaml")
BENZENE = molecules.structure("structures/benzene.yaml")


@figure("f4-12-small-letters", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Left cyclohexane with all its atoms: six carbons in a ring and two hydrogens on each. Its line has large letters, C 1 C C C C C 1, and its "
            "formula is C6H12. Right benzene: six carbons and one hydrogen on each. Its line has small letters, c 1 c c c c c 1, and its formula is C6H6.")
def small_letters(c):
    page(c, FULL, 2.55)
    for x, mol, small, want, name in ((3.3, CYCLO, False, "C1CCCCC1", r"cyclohexane, $\mathrm{C_6H_{12}}$"),
                                      (10.1, BENZENE, True, "c1ccccc1", r"benzene, $\mathrm{C_6H_6}$")):
        toks = write(mole.read(want), [1, 2, 3, 4, 5, 6], cuts=[(6, 1)], small=small)
        assert text(toks) == want
        whole(c, mol, (x, 4.05), bond=0.92)
        line(c, x, 1.15, toks, pitch=0.36, size="Large", centre=True)
        c.text((x, 0.4), rf"\strut {name}", color="mutedtext")
    c.segment((6.7, 0.4), (6.7, 6.0), color="light", width=0.8)
