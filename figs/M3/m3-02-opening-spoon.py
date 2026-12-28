"""M3, Chapter 2, The opening. A spoon and ten windows, nine of them closed."""

# names
from _m3 import GREY, LINE, page, rect, says, words
from _m3_02 import WIDTHS, spoon, window

from chb.figlib import FULL, figure, tint
# end

H = 2.35


@figure("m3-02-opening-spoon", size=(FULL, H), kind="drawing",
        alt="A steel spoon with ten small windows below it, from 10 cm to 0.1 nm wide. The first is open and shows the spoon, and nine have a question mark.")
def draw(c):
    page(c, FULL, H)
    spoon(c, 1.7, 4.35, 10.0)
    words(c, 6.7, 5.5, "10 cm", colour="mutedtext")
    for k in range(10):
        x = 0.13 + 1.33 * k
        if k == 0:
            window(c, 0, x, 1.35, 1.2, small=False)
        else:
            rect(c, x, 1.35, x + 1.2, 2.55, colour=LINE, width=1.0, fill=tint(GREY, 0.78))
            words(c, x + 0.6, 1.95, "?")
        words(c, x + 0.6, 1.05, WIDTHS[k])
    says(c, 13.35, 0.35, "drawn, each window ten times as narrow as the one before")
