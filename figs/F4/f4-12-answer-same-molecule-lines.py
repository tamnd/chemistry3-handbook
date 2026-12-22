"""F4, Chapter 12, fig:smi-answer-same. The five molecules C4H10O with an oxygen, and the numbers of their lines."""

from _f4_12 import MARK
from _f4_12_problems import SAME, drawn, page, skeleton

from chb.figlib import FULL, figure


@figure("f4-12-answer-same-molecule-lines", size=(FULL, 1.3), aspect="auto", kind="drawing",
        alt="Five skeletal formulas. Butan-1-ol has the lines 1, 2 and 11, 2-methylpropan-1-ol the lines 3 and 7, 2-methylpropan-2-ol the lines 4 and 10, butan-2-ol the lines 5, 8 and 12, "
            "and diethyl ether the lines 6 and 9.")
def same(c):
    page(c, FULL, 1.3)
    left = 0.0
    for (name, (words, angles, some)), w in zip(SAME.items(), (2.4, 3.1, 3.1, 2.4, 2.4), strict=True):
        x = left + w / 2
        skeleton(c, drawn(words, angles), (x, 2.25), 0.52)
        c.text((x, 1.0), rf"\strut {name}", size="small")
        c.text((x, 0.45), r"\strut " + ", ".join(str(n) for n in sorted(some)), color=MARK)
        if left:
            c.segment((left, 0.3), (left, 3.0), color="light", width=0.8)
        left += w
