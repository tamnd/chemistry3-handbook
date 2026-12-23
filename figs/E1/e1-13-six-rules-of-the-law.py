"""E1, Chapter 13, fig:cla-six-rules. The six common criteria for claims on cosmetics, and a question of our own for each."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT
from _e1_label import STRUT

from chb.figlib import FULL, figure, table

RULES = (("legal compliance", "Is it praise for keeping the law?"), ("truthfulness", "Is it in the pack at all?"),
         ("evidential support", "Who measured it, and can I see it?"), ("honesty", "Is it more than the test has shown?"),
         ("fairness", "Does it speak badly of others?"), ("informed decision-making", "Do I understand it?"))


@figure("e1-13-six-rules-of-the-law", size=(FULL, 1.95), kind="graph",
        alt="A table with six rows: legal compliance, truthfulness, evidential support, honesty, fairness, informed decision-making. Beside each a short "
            "question, for example Who measured it, and can I see it?")
def rules(c):
    page(c, FULL, 1.95)
    t = table.Table(c, [[STRUT + x for x in r] for r in RULES], head=[STRUT + "rule of the law", STRUT + "your question"], widths=(5.2, 7.0), height=0.62, at=(0.55, 4.75), align="left",
                    pad=0.16)
    t.tint(col=0, color=BACK_SIDE)
    t.tint(col=1, color=FRONT)
