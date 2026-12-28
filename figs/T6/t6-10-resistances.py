"""T6, Chapter 10, section 1. Resistances as blocks whose lengths add."""

# names
from _t6 import page, says, words
from _t6_10 import FILM, REACT, bar

from chb.figlib import FULL, figure
# end

H = 2.5


@figure("t6-10-resistances", size=(FULL, H), kind="drawing",
        alt="Three rows of blocks. In each row a grey block of the film has the same length. The green block of the surface is ten times as long in the first row, equal in the second and a tenth in the third. Beside the rows stand the sums 1100, 200 and 110 seconds for a metre.")
def way(c):
    page(c, FULL, H)
    words(c, 1.6, 5.95, "surface")
    words(c, 6.3, 5.95, "resistance")
    words(c, 12.2, 5.95, "sum, s/m")
    for k, (surface, name) in enumerate(((1000, "slow"), (100, "ten times faster"), (10, "once more"))):
        y = 4.45 - 1.5 * k
        words(c, 1.6, y + 0.4, name)
        end = bar(c, 3.2, y, ((100, FILM), (surface, REACT)), 0.0072, h=0.8, names=(None, "surface" if k == 0 else None))
        words(c, 12.2, y + 0.4, str(100 + surface))
        if k:
            words(c, end + 0.2, y + 0.4, "film and surface" if k == 1 else "film, and a thin rest", pos="right", colour="mutedtext")
    words(c, 3.56, 5.5, "film", colour="mutedtext")
    says(c, 13.35, 0.4, "computed")
