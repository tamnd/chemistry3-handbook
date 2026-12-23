"""S2, Chapter 7, fig:rai-lab-box-chart. Two empty lids to draw the drops in, with the words cold and warm."""

from _s2 import CM, Art, box, page
from _s2_07 import LID
from _s2_steam import tag
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-lab-box-chart", size=(FULL, 2.4), kind="drawing",
        alt="Two empty rounded frames side by side stand for the two lids. The left one is marked cold, with a box of cold water under the word. The "
            "right one is marked warm.")
def lab_box_chart(c):
    page(c, FULL, 2.4)
    h = CM * 2.4 - 0.05
    for x0, word in ((0.05, "cold"), (6.91, "warm")):
        a = Art(c)
        a.shape(box(x0, 0.95, x0 + 6.5, h, 0.4), "#FFFFFF", LID["cool"][1], 2.4)
        a.shape(box(x0 + 0.25, 1.2, x0 + 6.25, h - 0.25, 0.25), "#FFFFFF", "#CFE3F5", 1.4)
        tag(a, (x0 + 3.25, 0.42), word)
