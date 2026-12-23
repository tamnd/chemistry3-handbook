"""O1, Chapter 1, fig:car-eight-amines. The eight amines C4H11N, sorted by the number of carbons on the nitrogen."""

from _o1_01 import CENTRE, IN, OUT, STRUT, near, page, shape, skeleton, written

from chb.figlib import FULL, figure, tint

ROWS = (("one carbon on N", IN, ("CCCCN", "CCC(C)N", "CC(C)CN", "CC(C)(C)N")), ("two carbons on N", CENTRE, ("CCCNC", "CC(C)NC", "CCNCC")), ("three", OUT, ("CCN(C)C",)))


def word(mol):
    n, o = len(mol.atoms), next(i for i, a in enumerate(mol.atoms) if a.symbol == "N")
    return shape(n + 4, [*((b.a, b.b) for b in mol.bonds), *((o, n + k) for k in range(4))])


ALL = [[written(s) for s in smiles] for _, _, smiles in ROWS]
assert len({word(m) for row in ALL for m in row}) == 8 and {m.formula for row in ALL for m in row} == {"C4H11N"}
for k, row in enumerate(ALL, 1):
    for m in row:
        assert len(near(m, next(i for i, a in enumerate(m.atoms, 1) if a.symbol == "N"))) == k


@figure("o1-01-answer-eight-amines", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="Eight skeletons. Four with an NH2 group on a chain or on a branched skeleton, three with NH between two carbons, and one with nitrogen between three carbons.")
def amines(c):
    page(c, FULL, 1.9)
    place = {0: [(1.72 + 3.34 * k, 3.65) for k in range(4)], 1: [(1.72 + 3.34 * k, 1.3) for k in range(3)], 2: [(11.74, 1.3)]}
    for j, ((words, colour, _), row) in enumerate(zip(ROWS, ALL, strict=True)):
        for mol, (x, y) in zip(row, place[j], strict=True):
            c.rounded_rect(x - 1.58, y - 0.95, x + 1.58, y + 0.95, 0.12, fill=tint(colour, 0.94), color=colour, width=0.8)
            skeleton(c, mol, (x, y + 0.2), 0.55)
            c.text((x, y - 0.65), STRUT + words.replace("three", "three carbons on N"), size="footnotesize", color=colour)
