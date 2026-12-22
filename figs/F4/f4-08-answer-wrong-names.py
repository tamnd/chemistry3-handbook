"""F4, Chapter 8, fig:chn-answer-wrong. The six molecules of the problem with the right chain, the right numbers and the reason."""

from _f4_chain import numbers, page, skeleton
from _f4_wrong import DRAWN, PLACES, RIGHT, SIX

from chb.figlib import FULL, figure


@figure("f4-08-answer-wrong-names", size=(FULL, 3.5), aspect="auto", kind="structure",
        alt="The six skeletons again. A band covers the parent chain, and the numbers run in the right direction. a 3-methylhexane, a longer chain. "
            "b 2-methylpentane, the other end. c 2,2,5-trimethylhexane, the other end. d 3-ethyl-4-methylhexane, the alphabet. "
            "e 3-methylpentane, a longer chain. f 3-ethyl-2-methylhexane, a longer chain.")
def answer_wrong_names(c):
    page(c, FULL, 3.5)
    for k, (mol, chain, (*_, right, why), (x, y)) in enumerate(zip(DRAWN, RIGHT, SIX, PLACES, strict=True)):
        d = skeleton(c, mol, (x, y + (0.8 if k == 2 else 0.65 if k < 3 else 0.35 if k == 5 else 0.45)), bond=0.78, highlight=chain)
        numbers(c, d, chain, gap=0.4)
        c.text((x - 1.85, 8.35 if k < 3 else y + 1.5), rf"\strut {'abcdef'[k]}", color="mutedtext")
        c.text((x, (5.4 if k < 3 else 0.75)), rf"\strut {right}")
        c.text((x, (4.95 if k < 3 else 0.3)), rf"\strut {why}", color="mutedtext")
