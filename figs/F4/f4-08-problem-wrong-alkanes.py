"""F4, Chapter 8, fig:chn-problem-wrong. Six molecules with a wrong name, numbered as the writer of the label did it."""

from _f4_chain import MINUS, numbers, page, skeleton
from _f4_wrong import DRAWN, PLACES, SIX

from chb.figlib import FULL, figure


@figure("f4-08-problem-wrong-alkanes", size=(FULL, 3.3), aspect="auto", kind="structure",
        alt="Six skeletons with the letters a to f. Below them stand the wrong names 2-ethylpentane, 4-methylpentane, 2,5,5-trimethylhexane, "
            "3-methyl-4-ethylhexane, 1,2-dimethylbutane and 2-methyl-3-propylpentane. The carbons are numbered as each wrong name counts them.")
def problem_wrong_alkanes(c):
    page(c, FULL, 3.3)
    for k, (mol, (_, chain, wrong, *_), (x, y)) in enumerate(zip(DRAWN, SIX, PLACES, strict=True)):
        d = skeleton(c, mol, (x, y), bond=0.78)
        numbers(c, d, chain, MINUS)
        c.text((x - 1.85, y + 1.45), rf"\strut {'abcdef'[k]}", color="mutedtext")
        c.text((x, (4.6 if k < 3 else 0.3)), rf"\strut {wrong}", color=MINUS)
