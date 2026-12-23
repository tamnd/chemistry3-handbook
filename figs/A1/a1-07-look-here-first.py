"""A1, Chapter 7, fig:edt-look-here. The ion of EDTA with four charges, and the six places that can hold a metal."""

from _a1_07 import CA, STRUT, TITRANT, page, tint

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import FILL

MOL = molecules.structure("structures/edta-4.yaml")
NITROGEN, OXYGEN = (5, 8), (1, 12, 16, 20)
assert [MOL.atoms[i - 1].symbol for i in NITROGEN + OXYGEN] == ["N"] * 2 + ["O"] * 4
assert [MOL.atoms[i - 1].charge for i in OXYGEN] == [-1] * 4


@figure("a1-07-look-here-first", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="The ion of EDTA, C10H12N2O8 with four minus charges, as a skeletal formula. Six places have a coloured disc: the two nitrogens in the middle and one "
            "oxygen with a minus charge at the end of each of the four arms.")
def look(c):
    page(c, FULL, 2.55)
    d = molecules.skeletal(c, MOL, at=(9.72, 3.6), bond=0.86)
    for i in NITROGEN:
        c.circle(d.atom(i), 0.34, n=40, fill=tint(CA, 0.72), color=CA, width=1.2, layer=FILL)
    for i in OXYGEN:
        c.circle(d.atom(i), 0.34, n=40, fill=tint(TITRANT, 0.72), color=TITRANT, width=1.2, layer=FILL)
    c.circle((3.6, 0.3), 0.17, n=24, fill=tint(CA, 0.72), color=CA, width=1.0)
    c.text((3.9, 0.3), STRUT + "two nitrogens", pos="right")
    c.circle((7.3, 0.3), 0.17, n=24, fill=tint(TITRANT, 0.72), color=TITRANT, width=1.0)
    c.text((7.6, 0.3), STRUT + "four oxygens", pos="right")
