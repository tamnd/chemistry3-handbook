"""F7, Chapter 7, fig:apt-where-from. For the check: three rows of the box C4v without their names."""

from _f7_07 import HEAD, KIND, ROWS, move, numbers, page

from chb.figlib import WIDE, figure


@figure("f7-07-check-where-from", size=(WIDE, 1.7), kind="drawing",
        alt="Three rows of numbers for the classes E, two C4, C2, two sigma v and two sigma d. Row a: 1, 1, 1, minus 1, minus 1. Row b: 1, minus 1, 1, 1, minus 1. Row c: 2, 0, minus 2, 0, 0.")
def rows(c):
    page(c, WIDE, 1.7)
    numbers(c, 2.6, 3.4, [ROWS["C4v"][r] for r in ("A2", "B1", "E")], cell=(1.3, 0.9), heads=[move(n, k) for k, n in HEAD["C4v"]],
            side=[r"\text{a}", r"\text{b}", r"\text{c}"], size="large", head_colours=[KIND[n[0]] for _, n in HEAD["C4v"]])
