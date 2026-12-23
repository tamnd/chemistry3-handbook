"""S1, Chapter 8, fig:bnd-letter-again. Mai opens the ball of paper and reads the letter."""

from _s1 import Art, hand, page, person, strip
from _s1_08 import sheet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-letter-again", size=(FULL, 2.2), kind="story",
        alt="Two pictures. One: Mai pulls the ball of paper open with two hands. Two: the sheet is open. It has many lines from the folds, and it says: Dear Mai, come and play. Sam.")
def letter_again(c):
    page(c, FULL, 2.2)
    (x0, y0, x1, _), (u0, _, u1, _) = strip(c, 2, FULL, 2.2)
    x = (x0 + x1) / 2 + 0.2
    mai = person(c, "mai", (x, y0 + 0.3), 0.72, left=(-1.15, 2.6), right=(1.15, 2.6), look=(0, -1))
    sheet(Art(c, (x, y0 + 0.3 + 0.72 * 1.75), warp=lambda p, q: (p, q * (1 - 0.12 * abs(p)) + 0.16 * abs(p))), 1.75, 1.45, creases=True, lines=False)
    for q in (-1.15, 1.15):
        hand(mai, "mai", (q, 2.6))
    a = Art(c, ((u0 + u1) / 2 + 0.25, 0.4))
    sheet(a, 4.7, 4.75, creases=True, lines=False)
    for y, w in ((3.75, "Dear Mai,"), (2.6, "come and play."), (1.35, "Sam")):
        a.word((0, y), w)
