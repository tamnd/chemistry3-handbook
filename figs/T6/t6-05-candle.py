"""T6, Chapter 5, fig:hys-candle. The flame of a candle and the pool of molten wax around its wick. The picture is a photograph, and the words stand beside it."""

from _t6 import page, words

from chb.figlib import FULL, figure

COLOURS = "real"
from chb.figlib import photo


@figure("t6-05-candle", size=(FULL, 2.55), kind="photograph",
        alt="A photograph of a red candle from near. A white and yellow flame stands on a bent black wick. Around the wick is a "
            "pool of clear molten wax, in which the flame is reflected.")
def views(c):
    page(c, FULL, 2.55)
    photo.show(c, photo.read("photos/candle-melts-its-wax"), 8.2, (0.1, 6.3), credit=False)
    words(c, 8.7, 5.2, ["The flame melts wax."], pos="right", gap=0)
    words(c, 8.7, 3.6, ["The wick lifts the", "molten wax to it."], pos="right", gap=0)
    words(c, 8.7, 1.8, ["The flame burns", "what it has melted."], pos="right", gap=0)
