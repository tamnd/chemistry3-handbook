"""F4, Chapter 10, fig:rin-problem-cages. Four molecules with two rings, for names with bicyclo."""

from _f4_ring import MARK, page, skeleton
from chb.figlib import FULL, figure, molecules

# Each path is one whole string, so that chb counts these four files only. A new structure record then does not make this picture old.
FILES = ("structures/bicyclo-3-2-0-heptane.yaml", "structures/bicyclo-3-2-1-octane.yaml", "structures/bicyclo-4-1-0-heptane.yaml", "structures/bicyclo-3-1-1-heptane.yaml")
FOUR = [molecules.structure(path) for path in FILES]


def bridges(mol):
    """The lengths of the three bridges between the two heads, the longest first."""
    heads = [n for n in range(len(mol.atoms)) if len(mol._near(n)) == 3]
    out = []
    for n in mol._near(heads[0]):
        last, k = heads[0], 0
        while n != heads[1]:
            last, n, k = n, next(m for m in mol._near(n) if m != last), k + 1
        out.append(k)
    return sorted(out, reverse=True)


assert [bridges(m) for m in FOUR] == [[3, 2, 0], [3, 2, 1], [4, 1, 0], [3, 1, 1]]
assert [len(m.atoms) for m in FOUR] == [7, 8, 7, 7]


@figure("f4-10-problem-bicyclo", size=(FULL, 1.35), aspect="auto", kind="structure",
        alt="Four numbered skeletons. 1: a ring of five and a ring of four with a shared side. 2: a ring of six with a bridge of two corners across "
            "it. 3: a ring of six and a ring of three with a shared side. 4: a ring of six with one corner as a bridge across it.")
def problem_bicyclo(c):
    page(c, FULL, 1.35)
    for k, mol in enumerate(FOUR):
        x = 1.9 + 3.3 * k
        skeleton(c, mol, (x, 1.7), 0.85)
        c.label((x - 1.5, 2.9), rf"\mathbf{{{k + 1}}}", pos="center", color=MARK)
