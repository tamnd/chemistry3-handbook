"""S15, Chapter 7, fig:run-sum-in-five-lines. The five lines of every sum with two masses."""

from _s15 import COUNTS, STRUT, page, table

from chb.figlib import FULL, figure

LINES = (("1. moles", r"4.00 g $\to$ 1.98 mol of H$_2$, \quad 16.0 g $\to$ 0.500 mol of O$_2$"), ("2. need", r"0.500 mol of O$_2$ need 1.00 mol of H$_2$"),
         ("3. have", r"1.98 mol of H$_2$ are there, so the O$_2$ runs out"), ("4. made", r"1.00 mol of H$_2$O $\to$ 18.0 g"), ("5. left", r"0.98 mol of H$_2$ $\to$ 1.98 g"))


@figure("s15-07-sum-in-five-lines", size=(FULL, 2.0), kind="drawing",
        alt="A table with five lines. Moles: 4.00 g to 1.98 mol of H2 and 16.0 g to 0.500 mol of O2. Need: 0.500 mol of O2 need 1.00 mol of H2. Have: 1.98 mol of H2 are there, so the O2 runs out. "
            "Made: 1.00 mol of H2O, 18.0 g. Left: 0.98 mol of H2, 1.98 g.")
def f(c):
    page(c, FULL, 2.0)

    def left(words):
        return lambda c, u, v: c.text((u - 5.0, v), STRUT + words, pos="right")

    table(c, 0.2, 4.85, [2.4, 10.6], [(a, left(b)) for a, b in LINES], high=0.9, colours=[None, None, COUNTS, None, None])
