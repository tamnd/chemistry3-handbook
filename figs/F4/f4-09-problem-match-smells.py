"""F4, Chapter 9, fig:grp-problem-esters. Five esters and six names."""

from _f4_groups import has, page, skeleton
from _f4_tags import STRUT, tint

from chb.figlib import FULL, figure, molecules

ESTERS = (
    (has(molecules.structure("structures/benzyl-acetate.yaml"), "ester"), (2.4, 6.5), 1.9),
    (has(molecules.structure("structures/methyl-propanoate.yaml"), "ester"), (7.0, 6.5), 1.7),
    (has(molecules.structure("structures/octyl-ethanoate.yaml"), "ester"), (4.3, 3.8), 3.7),
    (has(molecules.structure("structures/methyl-salicylate.yaml"), "ester", "alcohol"), (11.3, 5.9), 1.7),
    (has(molecules.structure("structures/ethyl-methanoate.yaml"), "ester"), (10.9, 3.45), 1.6),
)
NAMES = ("ethyl methanoate", "propyl methanoate", "octyl ethanoate", "benzyl ethanoate", "methyl propanoate", "methyl 2-hydroxybenzoate")


@figure("f4-09-problem-match-smells", size=(FULL, 3.3), aspect="auto", kind="structure",
        alt="Five skeletons of esters with the letters a to e. a: a ring with CH2, O and a C=O with one more carbon. b: a "
            "short chain with C=O and O and one carbon after it. c: a long chain of eight carbons on the O. d: a ring with OH "
            "and beside it C=O with O and one carbon. e: a C=O with H, an O and two carbons. Below stand six cards with the "
            "names ethyl methanoate, propyl methanoate, octyl ethanoate, benzyl ethanoate, methyl propanoate and methyl "
            "2-hydroxybenzoate.")
def problem_match_smells(c):
    page(c, FULL, 3.3)
    for k, (mol, (x, y), left) in enumerate(ESTERS):
        skeleton(c, mol, (x, y), 0.75)
        c.text((x - left, y + 0.75), rf"\strut \textbf{{{'abcde'[k]}}}", color="mutedtext")
    for k, name in enumerate(NAMES):
        x, y = 0.35 + 4.3 * (k % 3), 1.25 - 0.9 * (k // 3)
        c.rounded_rect(x, y, x + 4.1, y + 0.7, 0.1, color="muted", width=0.8, fill=tint("#B45309", 0.9))
        c.text((x + 2.05, y + 0.35), STRUT + name)
