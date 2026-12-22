"""F4, Chapter 10, fig:rin-nicotinic. The acid group at place 2, 3 or 4 of pyridine."""

from chb.figlib import FULL, figure, molecules, tint

from _f4_hetero import inside, places, tip
from _f4_ring import COUNT, MARK, MINUS, bonded, molecule, page

NAMES = ("pyridine-2-carboxylic-acid", "nicotinic-acid", "pyridine-4-carboxylic-acid")
MOLS = [molecules.structure(f"structures/{n}.yaml") for n in NAMES]


def ways(mol):
    """The way from nitrogen on which the acid has the lower number, and this number."""
    n = next(k for k, a in enumerate(mol.atoms, 1) if a.symbol == "N")
    ring = [k + 1 for k in next(r for r in mol.rings())]
    i = ring.index(n)
    both = [ring[i:] + ring[:i], (ring[i:] + ring[:i])[:1] + (ring[i:] + ring[:i])[:0:-1]]
    acid = next(k + 1 for k, a in enumerate(mol.atoms) if a.symbol == "C" and k + 1 not in ring)
    return min(((next(p for p, a in enumerate(w, 1) if acid - 1 in mol._near(a - 1)), bonded(mol, w)) for w in both))


ALL = [ways(m) for m in MOLS]
assert [p for p, _ in ALL] == [2, 3, 4] and len({m.formula for m in MOLS}) == 1
assert all(places(m, w) == [1] for m, (_, w) in zip(MOLS, ALL, strict=True))


@figure("f4-10-nicotinic-acid", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Three pyridine rings with nitrogen at the bottom, number 1. The COOH group is at place 2 in the first, at place 3 in the second and at "
            "place 4 in the third. The second one stands on a coloured ground and is vitamin B3.")
def nicotinic(c):
    page(c, FULL, 2.0)
    c.rounded_rect(4.85, 0.12, 9.1, 4.95, 0.12, fill=tint(MARK, 0.9), color=None)
    for (place, w), mol, x in zip(ALL, MOLS, (2.35, 6.7, 11.05), strict=True):
        side = [tip(mol, w[0], w, -90, f) for f in (False, True)]
        up = max(side, key=lambda m: m.xy[w[1] - 1][0])                      # the count goes to the right side
        d = molecule(c, up, (x, 2.6), bond=0.85, around=w)
        inside(c, d, {w[0]: "1", w[place - 1]: str(place)}, w, {w[0]: MINUS, w[place - 1]: COUNT})
        c.text((x, 1.0), rf"\strut \textbf{{place {place}}}", color=COUNT)
        c.text((x, 0.45), r"\strut " + ("vitamin B3" if place == 3 else f"pyridine-{place}-carboxylic acid"), color="mutedtext")
