"""Shared by f4-08-problem-wrong-alkanes and f4-08-answer-wrong-names: six molecules, the chain that the writer of the label
followed, and the wrong label."""

from _f4_chain import along, best_chain, branches, name_of

from chb.figlib import molecules

SIX = ((molecules.structure("structures/3-methylhexane.yaml"), (4, 3, 5, 6, 7), "2-ethylpentane", "3-methylhexane", "a longer chain"),
       (molecules.structure("structures/2-methylpentane.yaml"), (6, 5, 4, 2, 1), "4-methylpentane", "2-methylpentane", "the other end"),
       (molecules.structure("structures/2-2-5-trimethylhexane.yaml"), (9, 7, 6, 5, 2, 1), "2,5,5-trimethylhexane", "2,2,5-trimethylhexane", "the other end"),
       (molecules.structure("structures/3-ethyl-4-methylhexane.yaml"), (9, 8, 6, 3, 2, 1), "3-methyl-4-ethylhexane", "3-ethyl-4-methylhexane", "the alphabet"),
       (molecules.structure("structures/3-methylpentane.yaml"), (2, 3, 5, 6), "1,2-dimethylbutane", "3-methylpentane", "a longer chain"),
       (molecules.structure("structures/3-ethyl-2-methylhexane.yaml"), (1, 2, 4, 5, 6), "2-methyl-3-propylpentane", "3-ethyl-2-methylhexane", "a longer chain"))
PLACES = ((2.3, 6.35), (6.75, 6.35), (11.2, 6.35), (2.3, 2.15), (6.75, 2.15), (11.2, 2.3))
for mol, chain, wrong, right, _ in SIX:
    assert name_of(mol) == right != wrong
    at = [k for k, _ in branches(mol, chain)]
    assert at == [int(ch) for ch in wrong if ch.isdigit()], (wrong, at)
DRAWN = [along(mol, list(chain)) for mol, chain, *_ in SIX]
RIGHT = [best_chain(mol) for mol, *_ in SIX]
