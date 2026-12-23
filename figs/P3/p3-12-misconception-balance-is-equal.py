"""P3, Chapter 12, fig:ext-misconception-balance-is-equal. The glass at balance, counted in three ways."""

import math

from _p3_12 import BAD, GIBBS, LEFT, RIGHT, RT, page, tex, words

from chb.figlib import FULL, figure

COLOURS = "real"
START = 15.8
assert abs(math.exp(-START / RT) * 588 - 1) < 0.01


@figure("p3-12-misconception-balance-is-equal", size=(FULL, 2.7), kind="drawing",
        alt="Three pairs of marks for carbon dioxide with water and for carbonic acid. The amounts: a tall bar of 588 and a thin line of 1. The starts from the "
            "table: two levels 15.8 kJ/mol apart. The chemical potentials: two levels at the same height.")
def three_counts(c):
    page(c, FULL, 2.7)
    low, high = 1.6, 5.0
    for k, (head, verdict, colour) in enumerate((("the amounts", "not equal", BAD), ("the starts in the table", "not equal", BAD),
                                                 ("the chemical potentials", "equal", GIBBS))):
        x = 2.3 + 4.45 * k
        words(c, (x, 6.35), head)
        words(c, (x, 0.35), verdict, color=colour)
        c.text((x - 0.85, 1.05), tex("CO2") + ", " + tex("H2O") if k else tex("CO2"), color=LEFT, size="footnotesize")
        c.text((x + 0.95, 1.05), tex("H2CO3"), color=RIGHT, size="footnotesize")
        if k == 0:
            c.path([(x - 1.35, low), (x - 0.35, low), (x - 0.35, high), (x - 1.35, high)], closed=True, color=LEFT, width=0.9, fill=LEFT)
            c.path([(x + 0.45, low), (x + 1.45, low), (x + 1.45, low + 0.02), (x + 0.45, low + 0.02)], closed=True, color=RIGHT, width=0.9, fill=RIGHT)
            c.text((x - 0.85, high), "588", pos="above", color=LEFT, gap=3)
            c.text((x + 0.95, low), "1", pos="above", color=RIGHT, gap=5)
        else:
            a, b = (2.0, 4.6) if k == 1 else (3.3, 3.3)
            c.segment((x - 1.45, a), (x - 0.25, a), color=LEFT, width=2.4)
            c.segment((x + 0.35, b), (x + 1.55, b), color=RIGHT, width=2.4)
            if k == 1:
                c.arrow((x + 0.05, a), (x + 0.05, b), color="ink", width=1.0)
                c.text((x - 0.05, 3.4), "15.8 kJ", pos="left", gap=2)
        if k:
            c.segment((x - 2.22, 0.6), (x - 2.22, 6.4), color="light", width=0.8)
