"""S1, Chapter 5, fig:clr-three-words. The picture of the cat under a sheet of clear plastic, baking paper and card."""

from _s1 import Art, page, strip
from _s1_05 import picture, sheet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-clear-cloudy-dark", size=(FULL, 2.2), kind="drawing",
        alt="Three pictures, each with the same picture of a cat and a sheet on it. One: a clear sheet, and the whole cat is there, with the word clear. Two: baking paper, and the cat is pale, with the word cloudy. Three: a white card, and no cat is there, with the word dark.")
def clear_cloudy_dark(c):
    page(c, FULL, 2.2)
    for (x0, _, x1, _), kind, word in zip(strip(c, 3, FULL, 2.2), ("plastic", "baking", "card"), ("clear", "cloudy", "dark"), strict=True):
        x = (x0 + x1) / 2
        picture(Art(c, (x + 0.2, 1.15), 0.95))
        sheet(Art(c, (x + 0.5, 0.95), 0.95), kind, 3.0, 3.3)
        Art(c).word((x, 0.5), word)
