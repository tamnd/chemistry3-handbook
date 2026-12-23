"""S2, Chapter 10, fig:wtr-problem-pairs. Four fresh things and four dry things."""

from _s2 import cards, page
from _s2_01 import leaf
from _s2_10 import GRAPE, PLUM, PRUNE, RAISIN, bread, dry_leaf, fruit

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-problem-pairs", size=(FULL, 3.4), kind="drawing",
        alt="Eight cards. 1: a green grape. 2: a purple plum. 3: a light slice of bread. 4: a green leaf. A: a dark prune with folds. B: a brown leaf with "
            "a rolled edge. C: a small brown raisin. D: a dark slice of bread with cracks.")
def problem_pairs(c):
    page(c, FULL, 3.4)
    q = cards(c, 3.4, "1234ABCD")
    fruit(q[0], (0, 0.95), 0.62, GRAPE)
    fruit(q[1], (0, 1.05), 1.0, PLUM)
    bread(q[2].sub((0, 0.15), 1.0))
    leaf(q[3], False)
    fruit(q[4], (0, 0.95), 0.72, PRUNE, 1.0)
    dry_leaf(q[5])
    fruit(q[6], (0, 0.85), 0.38, RAISIN, 1.0)
    bread(q[7].sub((0, 0.15), 1.0), dry=True)
