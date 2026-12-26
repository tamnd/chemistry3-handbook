"""S15, Chapter 9, fig:mlr-ten-times-each-step. Seven cups, and each has a tenth of the concentration of the cup before it."""

from _s15 import page
from _s15_09 import DOT, cup, hop, words

from chb.figlib import FULL, figure

SHARES = ["1", "0.1", "0.01", "0.001", "0.0001", "0.00001", "0.000001"]
assert all(abs(float(s) * 10 ** k - 1) < 1e-9 for k, s in enumerate(SHARES))


@figure("s15-09-ten-times-each-step", size=(FULL, 1.95), kind="drawing",
        alt="Seven cups in a row. From each cup 1 mL goes into the next one, and water fills it up to 10 mL. The numbers under them go from 1 over 0.1 and 0.01 down to 0.000001.")
def f(c):
    page(c, FULL, 1.95)
    words(c, 6.67, 4.6, "each time: 1 mL goes on, and water fills it up to 10 mL")
    for k, share in enumerate(SHARES):
        x = 1.1 + 1.855 * k
        cup(c, x, 1.5)
        words(c, x, 1.12, share)
        words(c, x, 0.55, "start" if k == 0 else f"step {k}", color="mutedtext")
        if k < 6:
            hop(c, x + 0.25, x + 1.6, 3.15, 0.35, "1 mL", DOT)
