"""S13, Chapter 12, fig:dec-near-is-not-inside. Radiation from a lamp on one apple, radioactive dust on the other one."""

from _s13 import page
from _s13_12 import apples

from chb.figlib import FULL, figure


@figure("s13-12-near-is-not-inside", size=(FULL, 2.5), kind="drawing",
        alt="Two apples. Over the left one hangs a source in a holder, and waves go from it through the apple. Under it stands the "
            "word irradiation. On the right one lie dark grains of dust, and short waves go out from each grain. Under it stands "
            "the word contamination.")
def two(c):
    page(c, FULL, 2.5)
    apples(c, True)
