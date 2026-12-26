"""I2, Chapter 9, fig:hsb-passport. The ion of mercury with four iodides and its passport with empty lines."""

from _i2 import passport
from _i2_complex import brackets, tetrahedron

from _i2_09 import STRUT, page

from chb.figlib import FULL, figure


@figure("i2-09-problem-passport", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Left the ion of mercury with four iodides at the corners of a tetrahedron, charge 2 minus. Right its passport. Filled in are the formula and four neighbours, "
            "tetrahedron. Oxidation number, d electrons, gap, spin, strongest constant and one ligand stays have a question mark.")
def problem(c):
    page(c, FULL, 2.0)
    tetrahedron(c, 2.6, 2.75, "Hg", ["I"] * 4, s=1.25)
    brackets(c, 2.6, 2.7, r"2-", w=1.75, h=1.9)
    c.text((2.6, 0.3), STRUT + "ideal, not measured", gap=0, color="mutedtext")
    facts = {k: "?" for k in ("oxidation number", "d electrons", "gap", "spin", "strongest constant", "one ligand stays")}
    passport(c, 6.0, 4.65, {"formula": r"$\mathrm{[HgI_4]^{2-}}$", "neighbours and shape": "4, tetrahedron", **facts}, w=7.2, left=3.9)
