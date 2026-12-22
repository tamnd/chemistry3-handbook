"""F4, Chapter 10, fig:rin-answer-six. The drawings for six names, with the atom or group at place 1 in colour."""

from _f4_ring import MARK, molecule, page, turned
from chb.figlib import FULL, figure, molecules

BROMOPHENOL = molecules.structure("structures/2-bromophenol.yaml")
ALDEHYDE = molecules.structure("structures/3-hydroxybenzaldehyde.yaml")
PYRIDINE = molecules.structure("structures/4-ethylpyridine.yaml")
KETONE = molecules.structure("structures/2-methylcyclopentan-1-one.yaml")
PROPANOL = molecules.structure("structures/2-phenylpropan-1-ol.yaml")
NAPHTHALENE = molecules.structure("structures/2-methylnaphthalene.yaml")


def atoms(mol, test):
    return [n for n in range(1, len(mol.atoms) + 1) if test(n)]


def near(mol, n):
    return [k + 1 for k in mol._near(n - 1)]


def is_(mol, n, symbol):
    return mol.atoms[n - 1].symbol == symbol


OH = atoms(BROMOPHENOL, lambda n: is_(BROMOPHENOL, n, "O"))
CHO = atoms(ALDEHYDE, lambda n: ALDEHYDE.atoms[n - 1].h == 1 and any(is_(ALDEHYDE, m, "O") for m in near(ALDEHYDE, n)))
CHO += [m for m in near(ALDEHYDE, CHO[0]) if is_(ALDEHYDE, m, "O")]
N = atoms(PYRIDINE, lambda n: is_(PYRIDINE, n, "N"))
CO = atoms(KETONE, lambda n: is_(KETONE, n, "O"))
CO += near(KETONE, CO[0])
CH2OH = atoms(PROPANOL, lambda n: is_(PROPANOL, n, "O"))
CH2OH += near(PROPANOL, CH2OH[0])
METHYL = atoms(NAPHTHALENE, lambda n: len(near(NAPHTHALENE, n)) == 1)
TWO = near(NAPHTHALENE, METHYL[0])[0]
SHARED = atoms(NAPHTHALENE, lambda n: len(near(NAPHTHALENE, n)) == 3 and n != TWO)
ONE = [n for n in near(NAPHTHALENE, TWO) if any(m in SHARED for m in near(NAPHTHALENE, n))]
assert [len(x) for x in (OH, CHO, N, CO, CH2OH, ONE)] == [1, 2, 1, 2, 2, 1]
SIX = ((BROMOPHENOL, OH, "2-bromophenol", 0), (ALDEHYDE, CHO, "3-hydroxybenzaldehyde", 0), (PYRIDINE, N, "4-ethylpyridine", 0),
       (KETONE, CO, "2-methylcyclopentan-1-one", 0), (PROPANOL, CH2OH, "2-phenylpropan-1-ol", 0), (NAPHTHALENE, ONE, "2-methylnaphthalene", 0))
assert [m.formula for m, *_ in SIX] == ["C6H5BrO", "C7H6O2", "C7H9N", "C6H10O", "C9H12O", "C11H10"]


@figure("f4-10-answer-draw-six", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Six skeletons with their names. 1: benzene with OH and Br on neighbours. 2: benzene with CHO and OH two corners apart. 3: a ring of six "
            "with N, and an ethyl group opposite. 4: a ring of five with a double bond to O, and a methyl group beside it. 5: a chain of three "
            "carbons with OH at one end and a benzene ring on the middle one. 6: two rings with a shared side, and a methyl group at place 2.")
def answer_draw_six(c):
    page(c, FULL, 2.9)
    for k, (mol, lit, name, deg) in enumerate(SIX):
        x, y = 2.4 + 4.4 * (k % 3), 5.85 - 3.65 * (k // 3)
        molecule(c, turned(mol, deg), (x, y), bond=0.7, highlight=lit)
        c.label((x - 2.1, y + 1.0), rf"\mathbf{{{k + 1}}}", pos="center", color=MARK)
        c.text((x, y - 1.55), rf"\strut {name}", color="mutedtext")
