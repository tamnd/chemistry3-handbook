"""P6, Chapter 8, fig:qui-check-wave. Four tones in no order. Do not show the answer."""

from _p6_08 import FULL, STORE, named, page, row

from chb.figlib import figure


@figure("p6-08-check-which-wave", size=(FULL, 3.0), kind="drawing",
        alt="Four rows of ten balls between two walls, with the names P, Q, S and U. The balls lie on 6, 1, 10 and 3 half waves.")
def f(c):
    page(c, FULL, 3.0)
    for i, (name, n) in enumerate(zip("PQSU", (6, 1, 10, 3))):
        y = 6.7 - 1.85 * i
        named(c, 1.2, y, name, r=0.26, color=STORE)
        row(c, 2.3, 12.4, y, n, 0.55, r=0.14)
