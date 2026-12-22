"""F4, Chapter 8, fig:chn-problem-seven. Five molecules with double bonds and two with a triple bond, without names."""

from collections import Counter

from _f4_chain import bent, page, skeleton

from chb.figlib import FULL, figure, molecules

SEVEN = ((molecules.structure("structures/3-methylbut-1-ene.yaml"), 1.7, 4.55), (molecules.structure("structures/2-methylbut-2-ene.yaml"), 5.0, 4.55),
         (molecules.structure("structures/4-methylpent-1-ene.yaml"), 8.3, 4.55), (molecules.structure("structures/hexa-1-5-diene.yaml"), 11.6, 4.55),
         (molecules.structure("structures/2-3-dimethylbut-2-ene.yaml"), 3.2, 1.35), (bent(molecules.structure("structures/pent-1-yne.yaml"), 0, 0, 60, 0), 6.9, 1.35),
         (molecules.structure("structures/3-3-dimethylbut-1-yne.yaml"), 10.6, 1.35))
assert Counter(m.formula for m, *_ in SEVEN) == {"C5H10": 2, "C6H12": 2, "C6H10": 2, "C5H8": 1}
assert [max(b.order for b in m.bonds) for m, *_ in SEVEN] == [2] * 5 + [3] * 2


@figure("f4-08-problem-seven-names", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Seven skeletons with the letters a to g. a to e have one or two double bonds, f and g have a triple bond at the end of the chain.")
def problem_seven_names(c):
    page(c, FULL, 2.4)
    for k, (mol, x, y) in enumerate(SEVEN):
        skeleton(c, mol, (x, y), bond=0.72)
        c.text((x - 1.3, y + 1.05), rf"\strut {'abcdefg'[k]}", color="mutedtext")
