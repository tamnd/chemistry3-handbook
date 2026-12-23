"""E1, Chapter 14, fig:day-what-else. Who takes iodine in a juice and who does not."""

from _e1 import page
from _e1_14 import GOOD, STOP
from _e1_ideas import box, link

from chb.figlib import FULL, figure


@figure("e1-14-what-else-takes-iodine", size=(FULL, 2.1), kind="map",
        alt="In the middle a box: a drop of iodine. Two arrows go to the left, to vitamin C and to other substances that give electrons easily, and both are counted. "
            "On the right stand two boxes with no arrow to them: vitamin C that air has changed, and water, sugar and citric acid. They are not counted.")
def what_else(c):
    page(c, FULL, 2.1)
    mid = box(c, 6.73, 2.7, 2.5, 1.0, ["a drop", "of iodine"], "#8A4B12", strong=True)
    left = [box(c, 2.35, y, 4.3, 0.95, t, GOOD) for y, t in ((3.6, "vitamin C"), (1.8, ["other substances that", "give electrons easily"]))]
    for b in left:
        link(c, mid, b)
    for y, t in ((3.6, ["vitamin C that air", "has changed already"]), (1.8, ["water, sugar,", "citric acid"])):
        box(c, 11.1, y, 4.3, 0.95, t, STOP)
    c.text((2.35, 4.75), r"\strut counted")
    c.text((11.1, 4.75), r"\strut not counted")
    c.segment((8.48, 1.2), (8.48, 4.3), color="muted", width=0.9, dash="dashed")
    c.text((6.73, 0.5), r"\strut So the number is the vitamin C that is left, and a little of others.", color="mutedtext")
