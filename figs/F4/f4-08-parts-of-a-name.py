"""F4, Chapter 8, fig:chn-parts. The name 2,2,4-trimethylpentane, cut into parts, and each part in the drawing."""

from _f4_chain import CHAIN, SIDE, WHERE, along, best_chain, branches, dots, name_of, numbers, page, skeleton
from _f4_tags import word

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/2-2-4-trimethylpentane.yaml")
PARTS = (("2,2,4-", 1.55, WHERE, "where"), ("tri", 0.95, SIDE, "how many"), ("methyl", 1.6, SIDE, "what"), ("pent", 1.25, CHAIN, "chain of 5"),
         ("ane", 1.05, "#475569", "single bonds"))
assert "".join(p[0] for p in PARTS) == name_of(MOL)


@figure("f4-08-parts-of-a-name", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="On the left the name 2,2,4-trimethylpentane in five tags: 2,2,4 says where, tri says how many, methyl says what, pent says a "
            "chain of five, and ane says single bonds. On the right the skeleton with the chain numbered 1 to 5 and three marked branches, "
            "two at carbon 2 and one at carbon 4.")
def parts_of_a_name(c):
    page(c, FULL, 1.95)
    x = 0.35
    for k, (words, w, colour, note) in enumerate(PARTS):
        x = word(c, x, 2.5, ((words, w, colour, ""),))
        mid, low = x - w / 2, 1.85 if k % 2 == 0 else 1.25
        c.segment((mid, 2.45), (mid, low + 0.2), color=colour, width=0.8)
        c.text((mid, low), rf"\strut {note}", color=colour)
    mol = along(MOL)
    d = skeleton(c, mol, (10.7, 2.65), bond=0.95)
    chain = best_chain(mol)
    side = [m for _, m in branches(mol, chain)]
    assert [k for k, _ in branches(mol, chain)] == [2, 2, 4] and len(side) == 3
    dots(c, d, chain, CHAIN)
    dots(c, d, side, SIDE, r=0.13)
    numbers(c, d, chain, WHERE)
