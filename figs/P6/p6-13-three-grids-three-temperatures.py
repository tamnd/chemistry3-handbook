"""P6, Chapter 13, fig:nei-three-grids. Three large sheets of the program, cold, near the change and warm."""

from _p6_13 import FULL, big, large, page, words
from chb.figlib import figure


@figure("p6-13-three-grids-three-temperatures", size=(FULL, 2.1), kind="drawing",
        alt="Three grids of 100 times 100 squares. At kT = 2.0 nearly all squares are dark, with small light spots. At 2.27 there "
            "are dark and light areas of all sizes. At 3.5 dark and light are mixed finely.")
def f(c):
    page(c, FULL, 2.1)
    a = 4.1
    for i, (t, name) in enumerate(((2.0, "$kT = 2.0$"), (2.27, "$kT = 2.27$"), (3.5, "$kT = 3.5$"))):
        x = 0.25 + (a + 0.32) * i
        big(c, x, 0.2, a, large(t))
        words(c, x + a / 2, 4.75, name)
