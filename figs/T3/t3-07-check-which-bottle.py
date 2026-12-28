"""T3, Chapter 7, fig:cgr-check-which-bottle. Check question: three readings, which bottle is which?"""

from _t3 import page, says, words
from _t3_03 import bar, Paper
from _t3_07 import YOUNG, bottle

from chb.figlib import FULL, figure


@figure("t3-07-check-which-bottle", size=(FULL, 2.8), kind="graph",
        alt="Three bars for the share of young carbon. Bottle P has 0.20, bottle Q has 1.00, bottle R has 0.")
def views(c):
    page(c, FULL, 2.8)
    f = Paper(c, (3.0, 11.0), (1.4, 6.2), (0, 3), (0, 1.0))
    f.left([0, 0.2, 0.4, 0.6, 0.8, 1.0], "share of young carbon $f$", grid=True)
    c.segment((3.0, 1.4), (11.0, 1.4), width=0.8)
    for i, (n, v) in enumerate((("P", 0.20), ("Q", 1.00), ("R", 0.0))):
        x = f.at(i + 0.5, 0)[0]
        bar(c, x - 0.6, 1.4, 1.2, f.at(0, v)[1] - 1.4, YOUNG)
        words(c, x, f.at(0, v)[1] + 0.25, f"{v:.2f}", colour=YOUNG)
        words(c, x, 1.0, f"bottle {n}")
    says(c, 13.0, 0.4, "invented")
