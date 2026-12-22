"""S13, Chapter 12, fig:dec-lamp-off-dust-stays. The same two apples when the source is gone."""

from _s13 import page
from _s13_12 import apples

from chb.figlib import FULL, figure


@figure("s13-12-lamp-off-dust-stays", size=(FULL, 2.5), kind="drawing",
        alt="The same two apples one hour later. The source over the left one is gone, and nothing goes out from the apple. On the "
            "right one the grains of dust are still there, and waves still go out from them.")
def two(c):
    page(c, FULL, 2.5)
    apples(c, False)
