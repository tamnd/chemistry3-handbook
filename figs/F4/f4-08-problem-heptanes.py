"""F4, Chapter 8, fig:chn-problem-heptanes. Nine drawings of heptanes: one molecule is there twice, and one is missing."""

from collections import Counter

from _f4_chain import along, bent, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

TWICE = molecules.structure("structures/3-methylhexane.yaml")
NINE = (along(molecules.structure("structures/heptane.yaml")), along(molecules.structure("structures/2-methylhexane.yaml")), along(TWICE),
        along(molecules.structure("structures/2-2-dimethylpentane.yaml")), along(TWICE, [4, 3, 5, 6, 7]),
        along(molecules.structure("structures/3-ethylpentane.yaml")), along(molecules.structure("structures/2-4-dimethylpentane.yaml")),
        bent(molecules.structure("structures/3-3-dimethylpentane.yaml"), -30, 30, 120, 60, -30, 30), along(molecules.structure("structures/2-2-3-trimethylbutane.yaml")))
SEEN = Counter(map(name_of, NINE))
assert SEEN["3-methylhexane"] == 2 and len(SEEN) == 8 and "2,3-dimethylpentane" not in SEEN
assert {m.formula for m in NINE} == {"C7H16"}


@figure("f4-08-problem-heptanes", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Nine skeletons with the numbers 1 to 9, each with seven carbons. The longest level part gets shorter from the first to the last.")
def problem_heptanes(c):
    page(c, FULL, 3.0)
    for k, mol in enumerate(NINE):
        x, y = 2.35 + 4.45 * (k % 3), 6.35 - 2.55 * (k // 3)
        skeleton(c, mol, (x, y), bond=0.62)
        c.text((x - 1.95, y + 0.75), rf"\strut {k + 1}", color="mutedtext")
