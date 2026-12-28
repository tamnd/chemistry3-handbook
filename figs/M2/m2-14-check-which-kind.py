"""M2, Chapter 14, fig:flp-check-kind. Three changes with three facts each. The numbers are made up."""

from _m2_14 import FULL, figure, page
from _m2_defects import table


@figure("m2-14-check-which-kind", size=(FULL, 1.75), kind="drawing",
        alt="A table of three changes. K: volume plus 0.4 percent, over at once at each heating and cooling, some lines split in two. L: volume minus 14 percent, days with a finely ground powder, all "
            "lines new. M: volume plus 2 percent, stopped when the piece is cooled quickly, all lines new.")
def which(c):
    page(c, FULL, 1.75)
    table(c, 0.3, 3.95, (1.4, 2.6, 4.7, 4.1), [["change", "volume", "how it goes", "powder pattern"],
          ["K", "+0.4 \\%", "at once, both ways", "some lines split in two"], ["L", "\N{MINUS SIGN}14 \\%", "days, faster with a seed", "all lines new"],
          ["M", "+2 \\%", "quick cooling stops it", "all lines new"]], line=0.78)
