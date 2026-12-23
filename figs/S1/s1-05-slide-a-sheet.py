"""S1, Chapter 5, fig:clr-slide-a-sheet. Five sheets on the same picture. The moving figure shows one of them at a time."""

from _s1 import Art, page
from _s1_05 import picture, sheet

from chb.figlib import FULL, figure

COLOURS = "real"
SHEETS = (("plastic", "plastic"), ("baking", "baking paper"), ("kitchen", "kitchen paper"), ("writing", "writing paper"), ("card", "card"))


@figure("s1-05-slide-a-sheet", size=(FULL, 3.5), kind="drawing",
        alt="The same picture of a cat five times, each with a sheet on it. Plastic: the cat is bright. Baking paper: the cat is pale. Kitchen paper: it is paler. Writing paper: there is only a trace of it. Card: there is no cat.")
def slide_a_sheet(c):
    page(c, FULL, 3.5)
    for k, (kind, word) in enumerate(SHEETS):
        x, y = (2.3 + 4.43 * k, 4.95) if k < 3 else (4.5 + 4.43 * (k - 3), 0.55)
        picture(Art(c, (x - 0.1, y + 0.55), 0.92))
        sheet(Art(c, (x + 0.2, y + 0.4), 0.92), kind, 3.0, 3.35)
        Art(c).word((x, y), word)
