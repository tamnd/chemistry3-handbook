"""F4, Chapter 8, fig:chn-endings. Four endings on the stem of four carbons, and the hydrogens that go with them."""

from _f4_chain import CHAIN, COUNT, MARK, SIDE, WHERE, page, skeleton
from _f4_tags import word

from chb.figlib import FULL, figure, molecules

ROWS = ((molecules.structure("structures/butane.yaml"), (("but", 0.95, CHAIN), ("ane", 1.0, COUNT)), "only single bonds", 0),
        (molecules.structure("structures/2e-but-2-ene.yaml"), (("but", 0.95, CHAIN), ("-2-", 0.75, WHERE), ("ene", 1.0, COUNT)), "one double bond", 1),
        (molecules.structure("structures/buta-1-3-diene.yaml"), (("buta", 1.1, CHAIN), ("-1,3-", 1.05, WHERE), ("di", 0.6, SIDE), ("ene", 1.0, COUNT)), "two double bonds", 2),
        (molecules.structure("structures/but-2-yne.yaml"), (("but", 0.95, CHAIN), ("-2-", 0.75, WHERE), ("yne", 1.0, COUNT)), "one triple bond", 2))
for mol, _, _, pairs in ROWS:
    assert mol.counts["C"] == 4 and mol.counts["H"] == 10 - 2 * pairs
    assert sum(b.order - 1 for b in mol.bonds) == pairs


@figure("f4-08-ene-and-yne", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Four rows. Butane has the ending ane, only single bonds and the formula C4H10. But-2-ene has the ending ene, one double bond and C4H8. "
            "Buta-1,3-diene has the ending diene, two double bonds and C4H6. But-2-yne has the ending yne, one triple bond and C4H6.")
def ene_and_yne(c):
    page(c, FULL, 2.45)
    for k, (mol, parts, say, _) in enumerate(ROWS):
        y = 5.4 - 1.5 * k
        word(c, 0.35, y - 0.31, tuple((*p, "") for p in parts))
        skeleton(c, mol, (6.3, y), bond=0.85)
        c.text((8.45, y), rf"\strut {say}", pos="right", gap=0)
        h = mol.counts["H"]
        c.text((12.1, y), rf"\strut $\mathrm{{C_4H_{{{h}}}}}$", pos="right", gap=0, color=MARK)
