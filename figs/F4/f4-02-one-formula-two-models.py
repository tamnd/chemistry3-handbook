"""F4, Chapter 2, fig:sym-two-models. Ethanol and dimethyl ether as balls and sticks, both with nine atoms. On the site they turn."""

from _f4_signs import MARK, STRUT, page
from _f4_skel import sticks

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

COLOURS = "real"
ONE, TWO = molecules.structure("structures/ethanol.yaml"), molecules.structure("structures/dimethyl-ether.yaml")
assert ch.atoms_of(ONE.formula) == ch.atoms_of(TWO.formula)


@figure("f4-02-one-formula-two-models", size=(FULL, 2.0), aspect="auto", kind="molecule-3d",
        alt="Two models with balls and sticks. Left, ethanol: carbon, carbon, oxygen in a row, with a hydrogen on the oxygen. Right, dimethyl "
            "ether: carbon, oxygen, carbon, and no hydrogen on the oxygen. Each has two carbon, six hydrogen and one oxygen atom.")
def one_formula_two_models(c):
    page(c, FULL, 2.0)
    for x, mol, name in ((3.45, ONE, "ethanol"), (10.0, TWO, "dimethyl ether")):
        sticks(c, mol, (x, 3.0), scale=0.98, turn=25, tilt=20)
        c.text((x, 0.95), STRUT + name)
        c.label((x, 0.4), ch.tex("C2H6O"), pos="center", color=MARK)
