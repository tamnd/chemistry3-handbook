"""F4, Chapter 9, fig:grp-one-two-three. Primary, secondary and tertiary alcohols."""

from _f4_groups import COUNT, MARK, dots, has, page, skeleton

from chb.figlib import FULL, figure, molecules

THREE = ((has(molecules.structure("structures/butan-1-ol.yaml"), "alcohol"), "primary"),
         (has(molecules.structure("structures/butan-2-ol.yaml"), "alcohol"), "secondary"),
         (has(molecules.structure("structures/2-methylpropan-2-ol.yaml"), "alcohol"), "tertiary"))


@figure("f4-09-one-two-three", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Three skeletons with four carbons and an OH. The carbon with the OH has a large dot, and its carbon neighbours "
            "have small dots: one in butan-1-ol, primary; two in butan-2-ol, secondary; three in 2-methylpropan-2-ol, "
            "tertiary.")
def one_two_three(c):
    page(c, FULL, 1.6)
    for k, (mol, word) in enumerate(THREE):
        x = 2.4 + 4.35 * k
        oxygen = next(i + 1 for i, a in enumerate(mol.atoms) if a.symbol == "O")
        seat = mol.neighbours(oxygen)[0]
        near = [n for n in mol.neighbours(seat) if n != oxygen]
        assert len(near) == k + 1
        d = skeleton(c, mol, (x, 2.75), 0.85)
        dots(c, d, [seat], COUNT, r=0.17)
        dots(c, d, near, MARK, r=0.11)
        c.text((x, 1.0), rf"\strut {mol.name}")
        c.text((x, 0.45), rf"\strut \textbf{{{k + 1}}} neighbour{'s' * (k > 0)}: {word}", color=MARK)
