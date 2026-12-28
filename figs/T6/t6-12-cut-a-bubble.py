"""T6, Chapter 12, section 1. One bubble and eight."""

# names
from _t6 import LINE, TANK, page, says, words
from _t6_12 import bubble, liquid

from chb.figlib import FULL, figure
# end

H = 2.35


@figure("t6-12-cut-a-bubble", size=(FULL, H), kind="drawing",
        alt="On the left one round bubble of 6 millimetres, with 113 cubic millimetres of air and 113 square millimetres of skin. An arrow leads to eight bubbles of 3 millimetres, with the same air and 226 square millimetres of skin.")
def way(c):
    page(c, FULL, H)
    liquid(c, 0.3, 1.7, 4.9, 5.75)
    liquid(c, 7.2, 1.7, 13.2, 5.75)
    bubble(c, 2.6, 3.7, 1.2, width=1.5)
    c.segment((1.4, 3.7), (3.8, 3.7), color=LINE, width=0.8)
    words(c, 2.6, 4.0, "6 mm")
    for i in range(8):
        x, y = 8.25 + 1.3 * (i % 4) + (0.32 if i > 3 else 0), 4.75 if i < 4 else 2.75
        bubble(c, x, y, 0.6, width=1.5)
    c.arrow((5.2, 3.7), (6.9, 3.7), color=TANK, width=2.0)
    words(c, 6.05, 4.3, ["the same", "air"])
    words(c, 2.6, 0.95, [r"skin $113\ \mathrm{mm^2}$", r"air $113\ \mathrm{mm^3}$"])
    words(c, 10.2, 0.95, [r"skin $8\times28 = 226\ \mathrm{mm^2}$", r"air $8\times14 = 113\ \mathrm{mm^3}$"])
    words(c, 10.2, 3.75, "3 mm each")
    says(c, 13.35, 0.25, "computed for balls")
