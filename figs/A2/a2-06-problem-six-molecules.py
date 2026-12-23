"""A2, Chapter 6, fig:cnm-six. Six molecules with a letter, for the first count of the problems."""

from _a2 import page
from _a2_06 import draw, words

from chb.figlib import FULL, figure

H = 2.9
SIX = (("benzene", "benzene", 0), ("acetone", "propan-2-one", 0), ("1-2-3-trimethylbenzene", "1,2,3-trimethylbenzene", 0),
       ("butan-1-ol", "butan-1-ol", 0), ("1-4-dichlorobenzene", "1,4-dichlorobenzene", 30), ("2-methylcyclopentan-1-one", "2-methylcyclopentan-1-one", 0))


@figure("a2-06-problem-six-molecules", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six skeletal formulas with letters: A benzene, B propan-2-one, C 1,2,3-trimethylbenzene, D butan-1-ol, E 1,4-dichlorobenzene, F 2-methylcyclopentan-1-one.")
def six(c):
    page(c, FULL, H)
    for k, (record, name, turn) in enumerate(SIX):
        x, y = 2.25 + 4.48 * (k % 3), 5.45 - 3.75 * (k // 3)
        draw(c, record, x + 0.2, y + 0.05, 0.75, turn)
        words(c, x - 1.95, y + 1.35, rf"\textbf{{{'ABCDEF'[k]}}}", pos="right", gap=0)
        words(c, x, y - 1.4, name)
