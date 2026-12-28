"""T6, Chapter 4, section 2, check question. Three lines without names."""

# names
from _t6 import LINE, page, says, words
from _t6_04 import chart, climb

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-04-check-slope", size=(FULL, H), kind="graph",
        alt="Three lines in the map of temperature and conversion. P starts at 300 degrees and ends at 340. Q starts at 300 degrees and ends at 440. R starts at 340 degrees and leans to the left: it ends at 300 degrees.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (2.2, 1.4, 11.2, 6.4), ts=(260, 460), tt=(260, 300, 340, 380, 420, 460))
    for name, a, b, dx in (("P", 300, 340, 0.3), ("Q", 300, 440, 0.0), ("R", 340, 300, -0.3)):
        climb(c, at, a, 0, b, 1, width=2.2, colour=LINE)
        words(c, at(b, 1)[0] + dx, at(b, 1)[1] + 0.3, name)
    says(c, 13.35, 0.4, "invented")
