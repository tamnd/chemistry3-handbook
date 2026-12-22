"""F4, Chapter 8, fig:chn-problem-eight. Eight alkanes without names, for the first problem."""

from _f4_chain import bent, longest, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

EIGHT = ((bent(molecules.structure("structures/2-4-dimethylpentane.yaml"), 30, 90, -30, 30, 90, -30), "2,4-dimethylpentane", 1.5, 5.55),
         (bent(molecules.structure("structures/3-3-dimethylpentane.yaml"), -30, 30, 120, 60, -30, 30), "3,3-dimethylpentane", 4.7, 5.55),
         (bent(molecules.structure("structures/2-3-5-trimethylhexane.yaml"), 30, 90, -30, 30, -90, -30, 30, -90), "2,3,5-trimethylhexane", 8.2, 5.55),
         (bent(molecules.structure("structures/3-ethyl-3-methylpentane.yaml"), 60, 0, 90, -90, -30, 0, 60), "3-ethyl-3-methylpentane", 11.8, 5.55),
         (bent(molecules.structure("structures/2-2-3-trimethylbutane.yaml"), 0, 90, -90, 0, 60, -60), "2,2,3-trimethylbutane", 1.5, 1.75),
         (bent(molecules.structure("structures/5-ethyl-3-methyloctane.yaml"), -30, 30, 90, -30, 30, -30, 30, 90, 30, 90), "5-ethyl-3-methyloctane", 4.5, 1.75),
         (bent(molecules.structure("structures/3-ethyl-2-5-dimethylhexane.yaml"), 30, 90, -30, -90, -30, 30, -30, 30, -90), "3-ethyl-2,5-dimethylhexane", 7.95, 1.75),
         (bent(molecules.structure("structures/5-tert-butylnonane.yaml"), 30, -30, 30, -30, -90, 180, 0, -90, 30, -30, 30, -30), "5-tert-butylnonane", 11.3, 1.75))
for mol, name, *_ in EIGHT:
    assert name_of(mol) == name, (name, name_of(mol))
assert [len(longest(m)[0]) for m, *_ in EIGHT] == [5, 5, 6, 5, 4, 8, 6, 9]


@figure("f4-08-problem-name-eight", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Eight skeletons with the letters a to h. They have between seven and thirteen carbons, and some of the chains turn a corner.")
def problem_name_eight(c):
    page(c, FULL, 2.9)
    for k, (mol, _, x, y) in enumerate(EIGHT):
        skeleton(c, mol, (x, y), bond=0.5)
        c.text((x - (1.5 if k in (5, 7) else 1.15), y + 1.35), rf"\strut {'abcdefgh'[k]}", color="mutedtext")
