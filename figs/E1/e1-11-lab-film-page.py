"""E1, Chapter 11, fig:led-lab-film-page. The page for the drawings of the lab: five empty rows."""

from _e1 import page
from _e1_11 import box, words

from chb.figlib import FULL, figure

ROWS = ("lamp", "white strip", "red strip", "yellow strip", "candle")


@figure("e1-11-lab-film-page", size=(FULL, 3.1), kind="drawing",
        alt="A page to fill in. Five rows, for the lamp, the white strip, the red strip, the yellow strip and the candle. Each row has a white mark for the slit at the "
            "left, an empty box for the band, and a line for notes. Above the boxes stands blue at the left and red at the right.")
def rows(c):
    page(c, FULL, 3.1)
    words(c, 2.75, 7.35, "slit")
    words(c, 3.55, 7.35, "blue", pos="right")
    words(c, 9.1, 7.35, "red", pos="left")
    c.arrow((4.6, 7.35), (8.2, 7.35), color="muted", width=0.9)
    words(c, 11.3, 7.35, "brightest, darkest place")
    for k, name in enumerate(ROWS):
        y = 6.0 - 1.35 * k
        words(c, 2.35, y + 0.48, name, pos="left")
        box(c, 2.7, y, 2.8, y + 0.95, fill="white", width=0.9)
        box(c, 3.5, y, 9.15, y + 0.95, width=0.9)
        for h in (0.1, 0.58):
            c.segment((9.5, y + h), (13.1, y + h), color="muted", width=0.6)
