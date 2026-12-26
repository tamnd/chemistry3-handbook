"""S15, Chapter 9, fig:mlr-dots-in-a-litre. One litre with 0.10, 0.20 and 0.40 mol, one dot for each 0.02 mol."""

from _s15 import page
from _s15_09 import N_A, window, words

from chb.figlib import FULL, figure

ONE_DOT = 0.02
assert f"{ONE_DOT * N_A:.1e}" == "1.2e+22"


@figure("s15-09-dots-in-a-litre", size=(FULL, 2.1), kind="particles",
        alt="Three boxes of one litre. The first has 5 dots and 0.10 mol/L, the second 10 dots and 0.20 mol/L, the third 20 dots and 0.40 mol/L.")
def f(c):
    page(c, FULL, 2.1)
    for x, amount, seed in ((0.6, 0.10, 3), (4.97, 0.20, 5), (9.34, 0.40, 8)):
        window(c, x, 1.55, 3.4, round(amount / ONE_DOT), seed)
        words(c, x + 1.7, 1.05, [f"{amount:.2f} mol in 1 L", f"{amount:.2f} mol/L"])
