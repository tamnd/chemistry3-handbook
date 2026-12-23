"""S15, Chapter 11, fig:bur-one-drop-too-many. Three moments in one glass: no colour, a pink cloud that fades, a pink that stays."""

from _s15 import page
from _s15_11 import CLEAR, FAINT, cloud, drop, glass, words

from chb.figlib import FULL, figure

COLOURS = "real"                                        # the pink of phenolphthalein is what the reader looks for


@figure("s15-11-one-drop-too-many", size=(FULL, 2.3), kind="drawing",
        alt="Three times the same glass. On the left the liquid is clear and nothing falls in. In the middle a drop falls in, and under it is a small pink cloud in the clear liquid. On the right a drop falls in, and the whole liquid is pale pink.")
def f(c):
    page(c, FULL, 2.3)
    for x, colour, falls, lines in ((2.3, CLEAR, False, ["acid with a dye:", "no colour"]), (6.73, CLEAR, True, ["a drop goes in:", "the pink fades"]),
                                    (11.16, FAINT, True, ["one more drop:", "the pink stays"])):
        if colour == CLEAR and falls:
            cloud(c, x, 3.2, 1.5, 1.2)
        glass(c, x, 1.35, 2.9, 3.0, 2.0, colour)
        if falls:
            drop(c, x, 4.75, 0.17)
        words(c, x, 0.85, lines)
