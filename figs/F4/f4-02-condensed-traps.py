"""F4, Chapter 2, fig:sym-condensed-traps. Four short lines that look alike, and four molecules."""

from _f4_signs import STRUT, page
from _f4_skel import whole

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

COLOURS = "real"
FOUR = (("CH3CH2OH", "ethanol", molecules.structure("structures/ethanol.yaml")),
        ("CH3OCH3", "dimethyl ether", molecules.structure("structures/dimethyl-ether.yaml")),
        ("CH3COCH3", "acetone", molecules.structure("structures/acetone.yaml")),
        ("CH3COOH", "acetic acid", molecules.structure("structures/acetic-acid.yaml")))
assert all(ch.atoms_of(f) == ch.atoms_of(m.formula) for f, _, m in FOUR)


@figure("f4-02-condensed-traps", size=(FULL, 1.65), aspect="auto", kind="structure",
        alt="Four condensed formulas, each with its drawing. CH3CH2OH, ethanol: the oxygen is at the end. CH3OCH3, dimethyl ether: the "
            "oxygen is between two carbons. CH3COCH3, acetone: the oxygen hangs on the middle carbon with a double bond. CH3COOH, "
            "acetic acid: two oxygens on one carbon, one with a double bond and one with a hydrogen.")
def condensed_traps(c):
    page(c, FULL, 1.65)
    for k, (f, name, m) in enumerate(FOUR):
        x = 1.7 + 3.36 * k
        c.label((x, 3.75), ch.tex(f), pos="center")
        whole(c, m, (x, 2.1), bond=0.7)
        c.text((x, 0.4), STRUT + name)
