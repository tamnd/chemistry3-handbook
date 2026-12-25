"""A3, Chapter 6, fig:flm-check-list. A short list of lines, and the band of the slit."""

from _a3 import page
from _a3_06 import grid, words
from _a3_numbers import PLASMA

from chb.figlib import WIDE, figure
import itertools

H = 2.2
COPPER = 213.853                         # the weak line of copper that Method 200.7 names beside the line of zinc
LIST = sorted([("zinc", PLASMA["Zn"][0]), ("copper", COPPER), ("nickel", PLASMA["Ni"][0]), ("manganese", PLASMA["Mn"][0]), ("iron", PLASMA["Fe"][0])], key=lambda t: t[1])
assert [a[0] for a, b in itertools.pairwise(LIST) if b[1] - a[1] < 0.035] == ["copper"]


@figure("a3-06-check-read-line-list", size=(WIDE, H), kind="drawing",
        alt="A list of five lines in nanometres: " + ", ".join(f"{n} {nm:.3f}" for n, nm in LIST) + ". Beside it stands: the slit lets through a band of 0.035 nanometres.")
def listing(c):
    page(c, WIDE, H)
    grid(c, 0.3, 5.3, (2.6, 2.6), [("metal", "line in nm"), *[(n, f"{nm:.3f}") for n, nm in LIST]], h=0.8)
    c.polygon([(6.9, 2.3), (9.9, 2.3), (9.9, 3.3), (6.9, 3.3)], fill="#F3E8FF", color="#86198F", width=1.2)
    words(c, 8.4, 2.8, "0.035 nm", color="#86198F")
    words(c, 8.4, 4.1, "the slit lets", "through", color="mutedtext")
    c.arrow((6.9, 1.95), (9.9, 1.95), color="#86198F", width=1.0, both=True)
