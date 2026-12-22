"""F4, Chapter 9, fig:grp-two-styles. Monosodium glutamate under two names."""

from _f4_groups import KINDS, MINUS, PLUS, glow, has, page, skeleton
from _f4_tags import COUNT, MARK, STRUT, tag

from chb.figlib import FULL, figure, molecules

# atoms: 1 O of the OH, 2 the C of the acid, 3 its O, 4 and 5 CH2, 6 the C with N, 7 N, 8 C, 9 O, 10 O with the minus
MOL = molecules.structure("structures/hydrogen-l-glutamate.yaml")
assert MOL.formula.startswith("C5H8NO4")


@figure("f4-09-two-styles-one-salt", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="The skeleton of the hydrogen glutamate ion with a sodium ion beside it. The end with O and a minus sign has a "
            "red band, the NH2 a green one, and the end with OH and C=O a yellow one. Below stand two names in tags: sodium "
            "hydrogen glutamate, and sodium 2-amino-5-hydroxy-5-oxopentanoate, with the parts in the colours of the bands.")
def two_styles_one_salt(c):
    page(c, FULL, 2.7)
    d = skeleton(c, MOL, (6.2, 5.2), 0.95)
    glow(c, d, [1, 2, 3], COUNT, 0.25)
    glow(c, d, [7], KINDS["amine"].colour, 0.25)
    glow(c, d, [8, 9, 10], KINDS["salt"].colour, 0.25)
    c.text((11.3, 5.2), r"\mathrm{Na^+}", color=PLUS, math=True)
    y = 2.3
    a = tag(c, 3.55, y, "sodium", 1.6, PLUS)
    b = tag(c, a + 0.2, y, "hydrogen", 1.9, COUNT)
    tag(c, b + 0.2, y, "glutamate", 2.2, MINUS)
    y = 0.95
    a = tag(c, 1.0, y, "sodium", 1.6, PLUS)
    b = tag(c, a + 0.2, y, "2-amino", 1.7, KINDS["amine"].colour)
    b = tag(c, b, y, "-5-hydroxy-5-oxo", 3.3, COUNT)
    b = tag(c, b, y, "pentan", 1.6, MARK)
    tag(c, b, y, "oate", 1.2, MINUS)
