"""S13, Chapter 6, fig:tea-fence-check. The seven prices of an atom without a name, for the check question."""

from _s13 import page
from _s13_06 import PRICES, bars, eV, fence_after

from chb.figlib import FULL, figure

X = PRICES["N"]
assert fence_after(X)[0] == 5 and len(X) == 7


@figure("s13-06-fence-check", size=(FULL, 2.3), kind="graph",
        alt="Seven bars for all the prices of an atom without a name, in electronvolts: 14.5, 29.6, 47.4, 77.5, 97.9, 552 and 667. "
            "There is no fence in the picture.")
def check(c):
    page(c, FULL, 2.3)
    bars(c, (1.0, 0.5, 12.5, 4.9), X, 700, numbers=[eV(v) for v in X])
    c.text((1.0, 5.4), "Price (eV)", pos="right", gap=0)
