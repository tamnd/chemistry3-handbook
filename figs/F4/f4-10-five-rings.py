"""F4, Chapter 10, fig:rin-five. Furan, thiophene, pyrrole, imidazole and pyridine with their numbers."""

from chb.figlib import FULL, figure, molecules

from _f4_hetero import inside, places, tip, way
from _f4_ring import MARK, MINUS, molecule, page

ROWS = tuple((name, molecules.structure(f"structures/{name}.yaml"), x) for name, x in
             (("furan", 1.35), ("thiophene", 4.0), ("pyrrole", 6.7), ("imidazole", 9.4), ("pyridine", 12.1)))
WAYS = [way(m) for _, m, _ in ROWS]
assert [places(m, w) for w, (_, m, _) in zip(WAYS, ROWS, strict=True)] == [[1], [1], [1], [1, 3], [1]]


@figure("f4-10-five-rings", size=(FULL, 1.6), aspect="auto", kind="structure",
        alt="Five rings with numbers. Furan, five corners, oxygen at 1. Thiophene, five corners, sulfur at 1. Pyrrole, five corners, NH at 1. "
            "Imidazole, five corners, NH at 1 and nitrogen at 3. Pyridine, six corners, nitrogen at 1.")
def five_rings(c):
    page(c, FULL, 1.6)
    for w, (name, mol, x) in zip(WAYS, ROWS, strict=True):
        d = molecule(c, tip(mol, w[0], w), (x, 2.25), bond=0.95, around=w)
        inside(c, d, {n: str(k) for k, n in enumerate(w, 1)}, w,
               {n: MINUS if k in places(mol, w) else "mutedtext" for k, n in enumerate(w, 1)})
        c.text((x, 0.42), rf"\strut \textbf{{{name}}}", color=MARK)
