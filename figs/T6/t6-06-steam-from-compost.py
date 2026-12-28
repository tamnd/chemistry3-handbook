"""T6, Chapter 6, fig:rwy-steam-from-compost. Heaps of compost in winter with steam above them. The picture is a photograph."""

from _t6 import page, words

from chb.figlib import FULL, figure

COLOURS = "real"
from chb.figlib import photo


@figure("t6-06-steam-from-compost", size=(FULL, 2.15), kind="photograph",
        alt="A photograph of brown heaps of compost behind a low wall. The trees behind them are bare. White steam rises from two "
            "places of the heaps.")
def views(c):
    page(c, FULL, 2.15)
    photo.show(c, photo.read("photos/compost-heaps-steam"), 9.2, (0.1, 4.75), credit=False)
    words(c, 9.7, 4.0, ["A winter day."], pos="right", gap=0)
    words(c, 9.7, 2.7, ["Nobody heats", "these heaps."], pos="right", gap=0)
    words(c, 9.7, 1.4, ["The steam comes", "from inside."], pos="right", gap=0)
