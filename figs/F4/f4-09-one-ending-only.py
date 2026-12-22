"""F4, Chapter 9, fig:grp-one-ending. Two groups of 3-hydroxybutan-2-one and one ending."""

from _f4_chain import numbers
from _f4_groups import KINDS, along, glow, groups, has, page, skeleton
from _f4_tags import tag

from chb.figlib import FULL, figure, molecules

# atoms: 1 CH3, 2 the C with OH, 3 its O, 4 the C of the C=O, 5 CH3, 6 the O of the C=O
MOL = has(molecules.structure("structures/3-hydroxybutan-2-one.yaml"), "ketone", "alcohol")


@figure("f4-09-one-ending-only", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="The skeleton of 3-hydroxybutan-2-one with the numbers 1 to 4. The C=O at carbon 2 has a green band and an arrow "
            "to the end of the name, -2-one. The OH at carbon 3 has a blue band and an arrow to the front of the name, "
            "3-hydroxy.")
def one_ending_only(c):
    page(c, FULL, 2.1)
    d = skeleton(c, MOL, (6.73, 3.72), 1.0)
    for kind, atoms in groups(MOL):
        glow(c, d, atoms, KINDS[kind].colour, 0.26)
    numbers(c, d, [5, 4, 2, 1], "#475569", gap=0.36)
    y = 0.95
    a = tag(c, 3.4, y, "3-hydroxy", 2.5, KINDS["alcohol"].colour, note="the OH goes to the front")
    b = tag(c, a, y, "butan", 1.7)
    tag(c, b, y, r"\textbf{-2-one}", 1.5, KINDS["ketone"].colour, note="the C=O has the ending")
