"""O3, Chapter 1: twenty five fifty twenty five."""

from _o3_01 import bars, page, two

from chb.figlib import FULL, figure


@figure("o3-01-twenty-five-fifty-twenty-five", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Two groups of three bars, in percent, for dark, mixed and light products. The halves stay together: 50, 0 and 50. All "
            "halves part: 25, 50 and 25.")
def twenty_five_fifty_twenty_five(c):
    page(c, FULL, 2.15)
    for (x0, y0, w, h), v in zip(two(c, 0.12, 0.2, 13.35, 4.45, ("the halves stay together", "all halves part"), 0.35), ((50, 0, 50), (25, 50, 25)), strict=True):
        bars(c, x0 + 1.45, y0 + 0.75, 5.4, v, ("dark", "mixed", "light"), wide=0.9, step=1.35, digits=" \\%")
