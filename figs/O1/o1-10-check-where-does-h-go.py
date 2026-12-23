"""O1, Chapter 10, fig:alk-check-where. Six alkenes."""

from _o1_10 import mid, page, words

from chb.figlib import FULL, figure

H = 2.2
SIX = [("propene", "propene"), ("2-methylpropene", "2-methylpropene"), ("2-methylbut-2-ene", "2-methylbut-2-ene"),
       ("1-methylcyclohexene", "1-methylcyclohexene"), ("2e-pent-2-ene", r"(\textit{E})-pent-2-ene"), ("3-methylbut-1-ene", "3-methylbut-1-ene")]


@figure("o1-10-check-where-does-h-go", size=(FULL, H), kind="drawing",
        alt="Six skeletal formulas: propene, 2-methylpropene, 2-methylbut-2-ene, 1-methylcyclohexene, (E)-pent-2-ene and 3-methylbut-1-ene.")
def where(c):
    page(c, FULL, H)
    for k, (record, show) in enumerate(SIX):
        x, y = 2.24 + 4.49 * (k % 3), 4.45 - 2.7 * (k // 3)
        mid(c, record, x, y + 0.15, bond=0.68)
        words(c, x, y - 1.15, show)
