"""M3, Chapter 2, Section 2.1. Ten pictures, each ten times as narrow as the one before."""

# names
from _m3 import page, says, words
from _m3_02 import WIDTHS, window

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("m3-02-nine-steps-into-a-spoon", size=(FULL, H), kind="drawing",
        alt="Ten square windows in two rows. A spoon, its edge, scratches, a net of grains, a place where three grains meet, a small round guest, a part of the guest, rows of atoms at its edge, cells of iron and the inside of one atom. A small red square in each is the whole of the next one.")
def draw(c):
    page(c, FULL, H)
    NAMES = ("the spoon", "its edge", "scratches", "a net of lines", "three grains", "a small guest", "part of the guest", "rows of atoms", "some cells",
             "inside one atom")
    for k in range(10):
        x, y = 0.13 + 2.68 * (k % 5), 4.65 - 3.45 * (k // 5)
        window(c, k, x, y, 2.4)
        words(c, x + 1.2, y - 0.3, WIDTHS[k])
        words(c, x + 1.2, y + 2.62, NAMES[k], colour="mutedtext")
    says(c, 13.35, 0.3, "drawn, the small square in each is the whole next one")
