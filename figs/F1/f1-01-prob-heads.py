"""F1, Chapter 1, fig:uni-prob-heads. Four heads of a column with the same number below, for a problem."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure

HEADS = (("$c$", "mmol/L"), ("$10^3\\,c$", "mol/L"), ("$c$", "$10^3$ mol/L"))


@figure("f1-01-prob-heads", size=(FULL, 1.55), panels=4, kind="drawing",
        alt="Four small tables with the number 4.5. The heads are: a, c over millimole per litre; b, ten to the three c over mole per litre; "
            "c, c over ten to the three mole per litre; d, c, then in brackets times ten to the minus three mole per litre.")
def prob_heads(*panels):
    for i, c in enumerate(panels):
        c.fixed = 1.0
        c.view(0, 2.9, -0.05, 3.05)
        c.polygon([(0, 0), (2.85, 0), (2.85, 3.0), (0, 3.0)], fill="#F6F4EE", color="muted", width=0.7)
        c.segment((0.12, 1.05), (2.73, 1.05), color="ink", width=0.9)
        c.text((1.42, 0.5), "4.5", pos="center", color=NUMBER)
        if i < 3:
            top, low = HEADS[i]
            c.text((1.42, 2.5), top, pos="center", color=WHOLE)
            c.segment((0.4, 2.05), (2.55, 2.05), color="ink", width=0.9)
            c.text((1.42, 1.6), low, pos="center", color=UNIT)
        else:
            c.text((1.42, 2.5), "$c$", pos="center", color=WHOLE)
            c.text((1.42, 1.7), r"($\times10^{-3}$ mol/L)", pos="center", color=UNIT)
