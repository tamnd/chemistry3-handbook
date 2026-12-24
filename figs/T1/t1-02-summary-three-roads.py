"""T1, Chapter 2, the summary. Three questions for a number at an arrow, and what goes wrong without them."""

from _t1 import MASS, page, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 2.75
ROWS = (("in how long?", "each hour", ["Without it an amount", "looks like a flow."]), ("of what?", "of the wet gas, by moles", ["Without it 78 and 76", "fight about the same air."]),
        ("for which basis?", "for 100 mol", ["Without it two tables", "do not fit together."]))


@figure("t1-02-summary-three-roads", size=(FULL, H), kind="drawing",
        alt="At the top an arrow with a number, 40 and a question mark. Under it three columns with the questions in how long, of what, for which basis. Each has an example of an answer, each hour, of the wet gas by moles, for 100 moles, and what goes wrong without it.")
def way(c):
    page(c, FULL, H)
    c.arrow((3.6, 5.95), (9.9, 5.95), color=MASS, width=2.0)
    words(c, 6.73, 6.4, "40", size="large")
    for k, (q, a, bad) in enumerate(ROWS):
        x = 0.2 + 4.45 * k
        c.path([(6.73, 5.85), (6.73, 5.3), (x + 2.1, 5.3), (x + 2.1, 4.75)] if k != 1 else [(6.73, 5.85), (6.73, 4.75)], arrow="->", width=0.9)
        card(c, x, 0.2, x + 4.2, 4.7)
        words(c, x + 2.1, 4.2, q, size="large")
        c.segment((x + 0.5, 3.75), (x + 3.7, 3.75), color=MASS, width=1.0)
        words(c, x + 2.1, 3.05, a, colour=MASS)
        words(c, x + 2.1, 1.35, bad, colour="mutedtext")
