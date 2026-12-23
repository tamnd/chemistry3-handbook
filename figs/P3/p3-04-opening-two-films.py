"""P3, Chapter 4, fig:one-opening-two-films. Ice melts in a glass, and the same pictures in the opposite order."""

from _p3_04 import BIG, page, say

from chb.figlib import FULL, figure, photo

COLOURS = "real"   # dark mode of the site keeps them
H = 3.45
ICE = [photo.read("photos/melting-ice-1"), photo.read("photos/melting-ice-2"), photo.read("photos/melting-ice-3"),
       photo.read("photos/melting-ice-4"), photo.read("photos/melting-ice-5")]


@figure("p3-04-opening-two-films", size=(FULL, H), kind="photograph",
        alt="Two rows of five photographs of a glass on a table. In the upper row a tall lump of ice sinks down and becomes water. In the lower row "
            "the glass of water comes first, and the ice grows out of it.")
def two_films(c):
    page(c, FULL, H)
    w, gap = 2.42, 0.14
    x0 = BIG - 5 * w - 4 * gap
    for y, row, name in ((8.72, ICE, "A"), (4.3, ICE[::-1], "B")):
        for k, p in enumerate(row):
            photo.show(c, p, w, at=(x0 + k * (w + gap), y), credit=False)
        say(c, x0 / 2, y - 1.95, name, size="Large")
