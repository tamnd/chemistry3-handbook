"""F4, Chapter 10, fig:rin-benzoic. Benzoic acid, sodium benzoate, salicylic acid and methylparaben."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import (
    COUNT,
    MARK,
    MINUS,
    PLUS,
    bonded,
    carried,
    locants,
    molecule,
    page,
    upright,
)

ACID = molecules.structure("structures/benzoic-acid.yaml")
SALT = molecules.structure("structures/benzoate.yaml")
SALICYLIC = molecules.structure("structures/salicylic-acid.yaml")
PARABEN = molecules.structure("structures/methylparaben.yaml")
ROWS = ((ACID, (4, 5, 6, 7, 8, 9), "benzoic acid", "", "drinks, E210"),
        (SALT, (4, 5, 6, 7, 8, 9), "sodium benzoate", "", "drinks, E211"),
        (SALICYLIC, (4, 9, 8, 7, 6, 5), "salicylic acid", "2-hydroxybenzoic acid", "creams for the skin"),
        (PARABEN, (5, 6, 7, 8, 10, 11), "methylparaben", "methyl 4-hydroxybenzoate", "creams, E218"))
assert [carried(m, w) for m, w, *_ in ROWS] == [[1], [1], [1, 2], [1, 4]]


@figure("f4-10-benzoic-family", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Four rings with a COO group at the top. Benzoic acid has COOH. Sodium benzoate has COO minus and a sodium ion beside it. Salicylic "
            "acid, 2-hydroxybenzoic acid, has an OH at place 2. Methylparaben, methyl 4-hydroxybenzoate, has COOCH3 at 1 and an OH at 4.")
def benzoic_family(c):
    page(c, FULL, 2.4)
    for k, (mol, way, name, system, use) in enumerate(ROWS):
        x = (1.35, 4.45, 7.8, 11.3)[k]
        bonded(mol, way)
        top = next(m + 1 for m in mol._near(way[0] - 1) if m + 1 not in way and mol.atoms[m].symbol == "C")
        d = molecule(c, upright(mol, top, way[0]), (x, 3.35), bond=0.62, around=way)
        on = carried(mol, way)
        if len(on) > 1:
            locants(c, d, {way[i - 1]: str(i) for i in on}, colour=COUNT, lit={way[0]: MINUS}, inside=0.28)
        if mol is SALT:
            c.label((x + 1.12, 4.05), r"\mathrm{Na^+}", pos="center", color=PLUS)
        c.text((x, 1.4), rf"\strut \textbf{{{name}}}", color=MARK)
        if system:
            c.label((x, 0.95), rf"\text{{\strut {system}}}", pos="center", size="footnotesize")
        c.label((x, 0.45), rf"\text{{\strut {use}}}", pos="center", color="mutedtext", size="footnotesize")
