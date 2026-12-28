"""M3, Chapter 2, Section 2.3. The same square with large and with small grains."""

# names
from _m3 import page, says, words
from _micro import cells, grains, starts

from chb.figlib import FULL, figure
# end

H = 2.2


@figure("m3-02-check-half-the-size", size=(FULL, H), kind="drawing",
        alt="Two squares of the same size. The left one has twelve grains, the right one has forty-eight grains, each half as wide.")
def draw(c):
    page(c, FULL, H)
    S = 4.1
    for x0, n, seed, name in ((1.9, 12, 4, "grains of the width $d$"), (7.45, 48, 9, "grains of the width $d/2$")):
        grains(c, cells(starts(n, S, S, seed), S, S), x0, 0.75, width=1.3)
        words(c, x0 + S / 2, 5.15, name)
    says(c, 13.35, 0.3, "drawn, for the question")
