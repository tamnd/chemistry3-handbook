"""F4, Chapter 9, fig:grp-ibuprofen. Ibuprofen from the end of its name to the inner bracket."""

from _f4_groups import COUNT, KINDS, MARK, glow, has, page, skeleton
from _f4_tags import STRUT, tag

from chb.figlib import FULL, figure, molecules

# atoms: 1 to 4 the 2-methylpropyl group, 5 to 8, 14 and 15 the ring, 9 and 10 the chain, 11 to 13 the acid
MOL = has(molecules.structure("structures/ibuprofen.yaml"), "acid")
ROWS = (("propanoic acid", "three carbons, and carbon 1", "is the one of the acid"),
        ("2-[4-( )phenyl]", "on carbon 2 a ring,", "and it has a branch on its carbon 4"),
        ("(2-methylpropyl)", "the branch: three carbons with", "a methyl group on the second"))


@figure("f4-09-ibuprofen-dissected", size=(FULL, 3.5), aspect="auto", kind="structure",
        alt="Three rows with the skeleton of ibuprofen. In the first a red band marks propanoic acid, the chain of three with "
            "the acid. In the second a green band marks the ring too: 4-phenyl. In the third a yellow band marks the last "
            "branch, 2-methylpropyl. At the left of each row stands the part of the name that has just been read.")
def ibuprofen_dissected(c):
    page(c, FULL, 3.5)
    parts = (([9, 10, 11, 12, 13], KINDS["acid"].colour), ([5, 6, 7, 8, 14, 15], MARK), ([1, 2, 3, 4], COUNT))
    for k, (words, first, second) in enumerate(ROWS):
        y = 7.4 - 2.9 * k
        d = skeleton(c, MOL, (9.7, y), 0.72)
        for atoms, colour in parts[: k + 1]:
            glow(c, d, atoms, colour, 0.21)
        tag(c, 0.5, y + 0.1, rf"\textbf{{{words}}}", 3.6, parts[k][1])
        c.text((0.5, y - 0.35), STRUT + first, size="footnotesize", color="mutedtext", pos="right")
        c.text((0.5, y - 0.8), STRUT + second, size="footnotesize", color="mutedtext", pos="right")
