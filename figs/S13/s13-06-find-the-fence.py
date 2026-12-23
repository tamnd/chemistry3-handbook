"""S13, Chapter 6, fig:tea-find-the-fence. An atom without a name: a fence is tried in two places."""

from _s13 import page
from _s13_06 import PRICES, bars, eV, fence, fence_after

from chb.figlib import FULL, figure

X = PRICES["C"]
assert fence_after(X)[0] == 4 and f"{X[2] / X[1]:.1f}" == "2.0" and f"{X[4] / X[3]:.1f}" == "6.1"


@figure("s13-06-find-the-fence", size=(FULL, 2.8), kind="graph",
        alt="Two graphs with the same six prices of an atom without a name: 11.3, 24.4, 47.9, 64.5, 392 and 490 electronvolts. On the "
            "left the fence stands after the second bar, and the price grows only 2.0 times there. On the right it stands after the "
            "fourth bar, and the price grows 6.1 times.")
def find(c):
    page(c, FULL, 2.8)
    for x0, k, words in ((0.4, 2, "a try"), (7.1, 4, "the place of the leap")):
        x1 = x0 + 5.9
        bars(c, (x0, 1.0, x1, 5.6), X, 520, groups=(k, 6 - k), numbers=[eV(v) for v in X])
        fence(c, x0 + k * 5.9 / 6, 1.0, 4.4, f"{X[k] / X[k - 1]:.1f} times", dash=k == 2, pos="above" if k == 2 else "above left")
        c.text(((x0 + x1) / 2, 0.45), words)
        c.text((x0, 6.6), "Price (eV)", pos="right", gap=0)
