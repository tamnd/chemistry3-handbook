"""F4, Chapter 8, fig:chn-answer-six. Six molecules drawn from their names, with the parent chain marked."""

from _f4_chain import CHAIN, SIDE, along, bent, best_chain, dots, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

SIX = ((molecules.structure("structures/2-methylhexane.yaml"), "2-methylhexane"), (molecules.structure("structures/3-ethylhexane.yaml"), "3-ethylhexane"),
       (molecules.structure("structures/2-3-4-trimethylpentane.yaml"), "2,3,4-trimethylpentane"), (molecules.structure("structures/2-2-dimethylbutane.yaml"), "2,2-dimethylbutane"),
       (bent(molecules.structure("structures/3-3-diethylpentane.yaml"), -60, 0, 0, -60, 90, 30, -90, -150), "3,3-diethylpentane"), (molecules.structure("structures/4-propan-2-yl-heptane.yaml"), "4-(propan-2-yl)heptane"))
COUNT_C = [len(m.atoms) for m, _ in SIX]
assert COUNT_C == [7, 8, 8, 6, 9, 10]


@figure("f4-08-answer-draw-six", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Six skeletons with their names and the count of their carbons: 2-methylhexane 7, 3-ethylhexane 8, 2,3,4-trimethylpentane 8, "
            "2,2-dimethylbutane 6, 3,3-diethylpentane 9 and 4-(propan-2-yl)heptane 10. The parent chain has teal dots, the branches have blue dots.")
def answer_draw_six(c):
    page(c, FULL, 3.1)
    for k, (mol, name) in enumerate(SIX):
        x, y = 2.3 + 4.45 * (k % 3), 6.0 - 3.85 * (k // 3)
        d = skeleton(c, mol if k == 4 else along(mol), (x, y), bond=0.7)
        main = best_chain(mol)
        dots(c, d, main, CHAIN)
        dots(c, d, [n for n in range(1, len(mol.atoms) + 1) if n not in main], SIDE, r=0.12)
        assert name_of(mol) == name
        c.text((x, y - 1.5), rf"\strut {name}")
        c.text((x, y - 1.92), rf"\strut {len(mol.atoms)} carbons", color="mutedtext")
