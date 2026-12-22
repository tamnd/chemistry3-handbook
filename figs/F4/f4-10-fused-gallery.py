"""F4, Chapter 10, fig:rin-fused. Three pairs of fused rings with the two atoms that belong to both."""

from chb.figlib import FULL, figure, molecules

from _f4_hetero import PURINE, purine
from _f4_ring import COUNT, MARK, MINUS, molecule, page, straight
from _f4_skel import dots

NAPHTHALENE, INDOLE, PURE = (molecules.structure(f"structures/{n}.yaml") for n in ("naphthalene", "indole", "purine"))
SHOWN = ((straight(NAPHTHALENE, 9, 4, 90), (4, 9), "naphthalene", 2.3), (straight(INDOLE, 4, 8, 90), (4, 8), "indole", 6.75),
         (purine(PURE, PURINE), (PURINE[3], PURINE[4]), "purine", 11.1))


def sizes(mol, shared):
    """The sizes of the two rings and the count of their atoms; the shared atoms are in both."""
    a, b = (set(r) for r in mol.rings())
    assert a & b == {n - 1 for n in shared}
    return len(a), len(b), len(a | b)


SIZES = [sizes(m, s) for m, s, *_ in SHOWN]
assert [sorted(s) for s in SIZES] == [[6, 6, 10], [5, 6, 9], [5, 6, 9]]


@figure("f4-10-fused-gallery", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Naphthalene, two rings of six. Indole and purine, a ring of six and a ring of five. In each the two atoms that belong to both rings "
            "are marked with a dot. Below, the count: 6 plus 6 minus 2 is 10, and 6 plus 5 minus 2 is 9 for the other two.")
def fused(c):
    page(c, FULL, 1.95)
    for (mol, shared, name, x), (a, b, n) in zip(SHOWN, SIZES, strict=True):
        d = molecule(c, mol, (x, 2.95), bond=0.92, around=tuple(range(1, len(mol.atoms) + 1)))
        dots(c, d, shared, MINUS, r=0.12)
        c.text((x, 1.05), rf"\strut \textbf{{{name}}}", color=MARK)
        c.label((x, 0.45), rf"{max(a, b)}+{min(a, b)}-2={n}", pos="center", color=COUNT)
