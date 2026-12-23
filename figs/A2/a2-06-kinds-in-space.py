"""A2, Chapter 6, fig:cnm-space. The three dimethylbenzenes as balls and sticks with a letter and a colour for each kind of carbon, the still picture of
interactive/kinds-in-space. The places come from the records (rdkit, ETKDGv3 and MMFF94)."""

from _a2 import page
from _a2_06 import balls, words

from chb.figlib import FULL, figure

H = 2.0
VIEWS = (("1-2-xylene", "1,2-dimethylbenzene", 4, (0, 0, 0)), ("1-3-xylene", "1,3-dimethylbenzene", 5, (0, 0, 0)), ("1-4-xylene", "1,4-dimethylbenzene", 3, (0, 0, 0)))


@figure("a2-06-kinds-in-space", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="The three dimethylbenzenes as balls and sticks, seen a little from the side. The balls of carbon have a letter for their kind: a to d in the 1,2 one, a to e in the 1,3 one, a to c in the 1,4 one.")
def space(c):
    page(c, FULL, H)
    for k, (record, name, count, _) in enumerate(VIEWS):
        x = 2.25 + 4.48 * k
        assert balls(c, record, x, 2.95, 0.56, 35, 40) == count
        words(c, x, 0.4, name)
