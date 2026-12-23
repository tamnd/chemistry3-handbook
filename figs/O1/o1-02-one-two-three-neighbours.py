"""O1, Chapter 2, fig:drw-one-two-three. Primary, secondary and tertiary carbon in the four bromides of C4H9Br."""

from _o1 import CENTRE, IN
from _o1_02 import STRUT, dots, page, record, skeleton
from chb.figlib import FULL, figure

H = 1.75
FOUR = (("1-bromobutane", "primary"), ("1-bromo-2-methylpropane", "primary"), ("2-bromobutane", "secondary"), ("2-bromo-2-methylpropane", "tertiary"))


@figure("o1-02-one-two-three-neighbours", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four skeletons with Br. A large dot marks the carbon that carries Br, and small dots mark the carbons beside it: one small dot in the "
            "first and in the second, two in the third, three in the fourth.")
def one_two_three_neighbours(c):
    page(c, FULL, H)
    for k, (file, word) in enumerate(FOUR):
        mol = record(file)
        x = 1.75 + 3.33 * k
        d = skeleton(c, mol, (x, 2.75), bond=0.82)
        br = next(i for i, a in enumerate(mol.atoms) if a.symbol == "Br")
        near = {i: [b.b if b.a == i else b.a for b in mol.bonds if i in (b.a, b.b)] for i in range(len(mol.atoms))}
        mid = near[br][0]
        side = [j for j in near[mid] if j != br]
        assert len(side) == {"primary": 1, "secondary": 2, "tertiary": 3}[word]
        dots(c, d, [j + 1 for j in side], IN, 0.12)
        dots(c, d, [mid + 1], CENTRE, 0.17)
        c.text((x, 0.95), STRUT + word, color=CENTRE)
        c.text((x, 0.45), STRUT + ("one neighbour", "two neighbours", "three neighbours")[len(side) - 1], color=IN)
