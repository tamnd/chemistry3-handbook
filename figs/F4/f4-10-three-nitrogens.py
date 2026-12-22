"""F4, Chapter 10, fig:rin-three-nitrogens. Pyridine, pyrimidine and purine with their nitrogen atoms."""

from chb.figlib import FULL, figure, molecules

from _f4_hetero import PURINE, floor, inside, nine, places, purine, tip, way
from _f4_ring import COUNT, MARK, MINUS, molecule, page

PYRIDINE, PYRIMIDINE = (molecules.structure(f"structures/{n}.yaml") for n in ("pyridine", "pyrimidine"))
SEVEN = molecules.structure("structures/purine.yaml")
WAYS = [way(m) for m in (PYRIDINE, PYRIMIDINE)]
assert [places(m, w) for m, w in zip((PYRIDINE, PYRIMIDINE), WAYS, strict=True)] == [[1], [1, 3]]


@figure("f4-10-three-nitrogens", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Pyridine with one nitrogen at place 1, pyrimidine with nitrogen at 1 and 3, and purine with nitrogen at 1, 3, 7 and 9. In purine the "
            "ring of six is the ring of pyrimidine, and the ring of five is the ring of imidazole.")
def three_nitrogens(c):
    page(c, FULL, 1.95)
    for mol, w, x, name in ((PYRIDINE, WAYS[0], 1.8, "pyridine"), (PYRIMIDINE, WAYS[1], 5.6, "pyrimidine")):
        up = tip(mol, w[0], w, 150)
        if len(places(mol, w)) == 2 and up.xy[w[2] - 1][1] > up.xy[w[0] - 1][1]:
            up = tip(mol, w[0], w, 150, True)
        d = molecule(c, up, (x, 2.75), bond=0.95, around=w)
        if name == "pyrimidine":
            floor(c, [d.atom(n) for n in w], COUNT)
        inside(c, d, {w[k - 1]: str(k) for k in places(mol, w)}, w, MINUS)
        c.text((x, 0.5), rf"\strut \textbf{{{name}}}", color=MARK)
    d = molecule(c, purine(SEVEN, PURINE), (10.3, 2.75), bond=0.95, around=PURINE)
    six, five = PURINE[:6], [PURINE[k] for k in (3, 4, 6, 7, 8)]
    floor(c, [d.atom(n) for n in six], COUNT)
    floor(c, [d.atom(n) for n in five], MARK)
    nine(c, d, PURINE, MINUS, MINUS, which=(1, 3, 7, 9))
    c.text((8.4, 1.35), r"\strut ring of pyrimidine", color=COUNT)
    c.text((11.7, 1.35), r"\strut ring of imidazole", color=MARK)
    c.text((10.3, 0.5), r"\strut \textbf{purine}", color=MARK)
