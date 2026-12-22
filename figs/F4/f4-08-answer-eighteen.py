"""F4, Chapter 8, fig:chn-answer-eighteen. All alkanes with eight carbons, in rows by the length of the parent chain."""

from _f4_chain import CHAIN, along, bent, best_chain, dots, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

ROWS = ((8, (molecules.structure("structures/octane.yaml"),)),
        (7, (molecules.structure("structures/2-methylheptane.yaml"), molecules.structure("structures/3-methylheptane.yaml"),
             molecules.structure("structures/4-methylheptane.yaml"))),
        (6, (molecules.structure("structures/3-ethylhexane.yaml"), molecules.structure("structures/2-2-dimethylhexane.yaml"),
             molecules.structure("structures/2-3-dimethylhexane.yaml"), molecules.structure("structures/2-4-dimethylhexane.yaml"),
             molecules.structure("structures/2-5-dimethylhexane.yaml"), molecules.structure("structures/3-3-dimethylhexane.yaml"),
             molecules.structure("structures/3-4-dimethylhexane.yaml"))),
        (5, (molecules.structure("structures/3-ethyl-2-methylpentane.yaml"), bent(molecules.structure("structures/3-ethyl-3-methylpentane.yaml"), -60, 0, -90, 0, -60, 90, 30),
             molecules.structure("structures/2-2-3-trimethylpentane.yaml"), molecules.structure("structures/2-2-4-trimethylpentane.yaml"),
             molecules.structure("structures/2-3-3-trimethylpentane.yaml"), molecules.structure("structures/2-3-4-trimethylpentane.yaml"))),
        (4, (molecules.structure("structures/2-2-3-3-tetramethylbutane.yaml"),)))
ALL = [m for _, row in ROWS for m in row]
assert [len(row) for _, row in ROWS] == [1, 3, 7, 6, 1] and len({name_of(m) for m in ALL}) == 18
assert {m.formula for m in ALL} == {"C8H18"}

@figure("f4-08-answer-eighteen", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Eighteen skeletons with eight carbons each, with their names, and the length of the parent chain beside each. One chain of eight, three of seven, seven of six, "
            "six of five and one of four carbons.")
def answer_eighteen(c):
    page(c, FULL, 3.6)
    for i, mol in enumerate(ALL):
        x, y = 2.3 + 4.45 * (i % 3), 8.4 - 1.5 * (i // 3)
        chain = best_chain(mol)
        d = skeleton(c, mol if i == 12 else along(mol), (x, y + 0.12), bond=0.33)
        dots(c, d, chain, CHAIN, r=0.075)
        c.text((x, y - 0.66), rf"\strut {name_of(mol)}")
        c.text((x - 1.9, y + 0.3), rf"\strut {len(chain)}", color=CHAIN)
