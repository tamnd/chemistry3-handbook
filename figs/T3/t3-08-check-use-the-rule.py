"""T3, Chapter 8, fig:dgr-check-use-the-rule. Six molecules for the check of the rule."""

from _t3 import page, words
from _t3_08 import mol

from chb.figlib import FULL, figure


@figure("t3-08-check-use-the-rule", size=(FULL, 3.4), kind="molecule-3d",
        alt="Six molecules with numbers. 1 is hexanoic acid, 2 is chlorobenzene, 3 is neopentyl glycol, 4 is dimethyl "
            "terephthalate, 5 is an oxygen atom between a methyl group and a carbon atom with three methyl groups, 6 is hexane.")
def views(c):
    page(c, FULL, 3.4)
    for k, (name, s) in enumerate((("hexanoic acid", 0.62), ("chlorobenzene", 0.6), ("neopentyl glycol", 0.7), ("dimethyl terephthalate", 0.52), ("MTBE", 0.75), ("hexane", 0.7))):
        x, y = (2.5, 7.0, 11.2)[k % 3], (6.4, 2.3)[k // 3]
        mol(c, x, y, name, s=s)
        words(c, x - 1.95, y + 1.45, f"{k + 1}", colour="mutedtext")
    c.segment((0.5, 4.45), (13.0, 4.45), color="light", width=0.8)
