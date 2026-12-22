"""F4, Chapter 9, fig:grp-problem-mend. Six molecules, each with a wrong name."""

from _f4_groups import MINUS, has, page, skeleton
from _f4_tags import STRUT

from chb.figlib import FULL, figure, molecules

SIX = (
    (has(molecules.structure("structures/butanal.yaml"), "aldehyde"), "butan-1-one"),
    (has(molecules.structure("structures/4-hydroxybutan-2-one.yaml"), "ketone", "alcohol"), "3-oxobutan-1-ol"),
    (has(molecules.structure("structures/propyl-ethanoate.yaml"), "ester"), "ethyl propanoate"),
    (has(molecules.structure("structures/2-methylbutan-1-ol.yaml"), "alcohol"), "2-ethylpropan-1-ol"),
    (has(molecules.structure("structures/3-aminopropan-1-ol.yaml"), "alcohol", "amine"), "1-aminopropan-3-ol"),
    (has(molecules.structure("structures/n-methylpropanamide.yaml"), "amide"), "1-methylpropanamide"),
)


@figure("f4-09-problem-wrong-ending", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="Six skeletons with the letters a to f, each over a wrong name in red. a: a chain of four with CHO at the end, "
            "butan-1-one. b: a chain of four with C=O at the second carbon and OH at the last, 3-oxobutan-1-ol. c: an ester "
            "with three carbons on the O and two with the C=O, ethyl propanoate. d: a chain of four with a methyl branch and "
            "OH, 2-ethylpropan-1-ol. e: a chain of three with NH2 and OH, 1-aminopropan-3-ol. f: a chain of three with C=O, "
            "NH and a methyl group, 1-methylpropanamide.")
def problem_wrong_ending(c):
    page(c, FULL, 2.8)
    for k, (mol, wrong) in enumerate(SIX):
        x, y = 2.35 + 4.4 * (k % 3), 5.7 - 3.45 * (k // 3)
        skeleton(c, mol, (x, y), 0.85)
        c.text((x - 2.05, y + 1.2), rf"\strut \textbf{{{'abcdef'[k]}}}", color="mutedtext")
        c.text((x, y - 1.45), STRUT + wrong, color=MINUS)
