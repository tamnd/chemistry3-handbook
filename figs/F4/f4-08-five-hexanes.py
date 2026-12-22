"""F4, Chapter 8, fig:chn-five-hexanes. The five alkanes with six carbons, with their names."""

from _f4_chain import CHAIN, SIDE, along, best_chain, dots, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

FIVE = tuple(molecules.structure(p) for p in ("structures/hexane.yaml", "structures/2-methylpentane.yaml", "structures/3-methylpentane.yaml",
                                              "structures/2-2-dimethylbutane.yaml", "structures/2-3-dimethylbutane.yaml"))
NAMES = [name_of(m) for m in FIVE]
assert NAMES == ["hexane", "2-methylpentane", "3-methylpentane", "2,2-dimethylbutane", "2,3-dimethylbutane"]
assert {m.formula for m in FIVE} == {"C6H14"}


@figure("f4-08-five-hexanes", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Five skeletons with six carbons. First row: hexane, a chain of six. 2-methylpentane and 3-methylpentane, chains of five with one "
            "branch. Second row: 2,2-dimethylbutane and 2,3-dimethylbutane, chains of four with two branches.")
def five_hexanes(c):
    page(c, FULL, 2.7)
    for mol, name, (x, y) in zip(FIVE, NAMES, ((2.4, 5.6), (6.9, 5.6), (11.2, 5.6), (4.6, 2.2), (9.2, 2.2)), strict=True):
        d = skeleton(c, along(mol), (x, y), bond=0.9)
        main = best_chain(mol)
        dots(c, d, main, CHAIN)
        dots(c, d, [n for n in range(1, 7) if n not in main], SIDE, r=0.12)
        c.text((x, y - 1.65), rf"\strut {name}")
