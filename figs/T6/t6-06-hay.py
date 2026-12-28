"""T6, Chapter 6, fig:rwy-hay. A haystack taller than a person, on a meadow in Romania. The picture is a photograph."""

from _t6 import page, words

from chb.figlib import FULL, figure

COLOURS = "real"
from chb.figlib import photo


@figure("t6-06-hay", size=(FULL, 2.6), kind="photograph",
        alt="A photograph of a tall yellow haystack on a green meadow with flowers. It is narrow at the top, where three poles "
            "stick out, and wide at the foot. Behind it are a wood and a blue sky.")
def views(c):
    page(c, FULL, 2.6)
    photo.show(c, photo.read("photos/haystack-bran"), 5.4, (0.4, 6.45), credit=False)
    words(c, 6.6, 5.6, ["Dry grass, piled up", "and left for months"], pos="right", gap=0)
    words(c, 6.6, 3.9, ["Warm or cold inside?"], pos="right", gap=0)
    words(c, 6.6, 2.2, ["From here nobody", "can tell."], pos="right", gap=0)
