"""T3, Chapter 6, fig:nrj-check-largest-band. Three invented accounts with four bars each."""

from _t3 import page, says, words
from _t3_06 import bar, key
from chb.figlib import FULL, figure


@figure("t3-06-check-largest-band", size=(FULL, 3.2), kind="drawing",
        alt="Three groups of four lying bars: warm, stir, part, dry. In plant A the bar for warm is the longest, in plant B stir, "
            "in plant C part. The longest bar of C is longer than all bars of A together, and longer than all bars of B together.")
def views(c):
    page(c, FULL, 3.2)
    for (name, v), y0 in zip((("A", (4, 1, 3, 2)), ("B", (1, 9, 2, 1)), ("C", (1, 1, 24, 3))), (6.9, 4.65, 2.4), strict=True):
        words(c, 0.6, y0 - 0.72, "plant " + name, pos="right")
        for i, (t, mj) in enumerate(zip(("warm", "stir", "part", "dry"), v, strict=True)):
            y = y0 - 0.48 * i
            words(c, 3.3, y, t, pos="left")
            bar(c, 3.4, y, mj, 2.65, 0.34, "current" if t == "stir" else "heat")
    key(c, 9.3, 6.9)
    says(c, 13.2, 0.3, "invented accounts")
