"""F4, Chapter 2, fig:sym-same-ratio. Ethene, cyclohexane and hex-1-ene: two hydrogens for each carbon in all three."""

from _f4_signs import STRUT, page
from _f4_skel import whole

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

COLOURS = "real"
THREE = ((1.75, "ethene", molecules.structure("structures/ethene.yaml"), 0.75),
         (5.7, "cyclohexane", molecules.structure("structures/cyclohexane.yaml"), 0.66),
         (10.75, "hex-1-ene", molecules.structure("structures/hex-1-ene.yaml"), 0.66))
for _, _, m, _ in THREE:
    a = ch.atoms_of(m.formula)
    assert a["H"] == 2 * a["C"] and set(a) == {"C", "H"}


@figure("f4-02-same-ratio", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Three molecules with all their atoms. Ethene, C2H4: two carbons with a double bond. Cyclohexane, C6H12: a ring of six "
            "carbons. Hex-1-ene, C6H12: a chain of six carbons with a double bond at its end. All three have two hydrogens for each carbon.")
def same_ratio(c):
    page(c, FULL, 1.95)
    for x, name, m, bond in THREE:
        whole(c, m, (x, 3.1), bond=bond)
        c.label((x, 1.0), ch.tex(m.formula), pos="center")
        c.text((x, 0.42), STRUT + name)
