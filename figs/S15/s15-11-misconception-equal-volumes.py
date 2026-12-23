"""S15, Chapter 11, fig:bur-misconception-equal-volumes. Two volumes that differ, and two amounts that are equal."""

from _s15 import COUNTS, MARK, TWO, page
from _s15_11 import ACID_ML, BASE_ML, HPLUS, words

from chb.figlib import FULL, figure, tint


@figure("s15-11-misconception-equal-volumes", size=(FULL, 2.6), kind="graph",
        alt="Two pairs of bars. On the left the volumes: 20.0 mL of acid and 17.5 mL of NaOH, not equal. On the right the amounts: 1.75 mmol of H+ and 1.75 mmol of OH-, equal.")
def f(c):
    page(c, FULL, 2.6)
    y = 1.6
    for x, pair, title, sign in ((3.2, ((ACID_ML, "20.0 mL", "acid"), (BASE_ML, "17.5 mL", "NaOH")), "the volumes", "not equal"),
                                 (10.1, ((HPLUS * 10, "1.75 mmol", r"H$^+$"), (HPLUS * 10, "1.75 mmol", r"OH$^-$")), "the amounts", "equal")):
        c.segment((x - 2.6, y), (x + 2.6, y), width=1.0)
        for k, (n, number, name) in enumerate(pair):
            u, high = x - 1.2 + 2.4 * k, n * 0.15
            c.path([(u - 0.75, y), (u + 0.75, y), (u + 0.75, y + high), (u - 0.75, y + high)], closed=True, width=0.9, fill=tint((COUNTS, TWO)[k], 0.7))
            words(c, u, y + high + 0.3, number)
            words(c, u, y - 0.35, name)
        words(c, x, 6.1, title)
        words(c, x, 0.55, sign, color=MARK)
    c.segment((6.65, 0.5), (6.65, 6.2), color="light", width=0.8)
