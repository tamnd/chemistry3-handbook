"""E1, Chapter 13, fig:cla-summary. The chapter as a map: back, front and dose."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, WARN
from _e1_ideas import box, link

from chb.figlib import FULL, figure


@figure("e1-13-summary-back-front-dose", size=(FULL, 3.1), kind="map",
        alt="A map. From a pack three arrows go to the back, the front and the use at home. The back leads to: most comes first, down to 1 percent. The front leads "
            "to: a claim becomes a question with four parts, and then to: how many people, and a second group. The use leads to: hazard, can it; and to: risk, how "
            "much and how likely.")
def idea(c):
    page(c, FULL, 3.1)
    top = box(c, 6.73, 7.3, 2.4, 0.75, "one pack", GREY, strong=True)
    for x, name, colour, steps in ((2.3, "the back", BACK_SIDE, (["six questions, and", "a law behind most"], ["most comes first,", r"down to 1\,\%"])),
                                   (6.73, "the front", FRONT, (["a claim becomes", "a question"], ["how many people,", "and which second group?"])),
                                   (11.16, "your use", WARN, (["hazard:", "what it can do"], ["risk: how much,", "and how likely?"]))):
        b = box(c, x, 5.55, 2.6, 0.75, name, colour, strong=True)
        link(c, top, b)
        for y, t in zip((3.55, 1.3), steps):
            n = box(c, x, y, 4.0, 1.2, t, colour)
            link(c, b, n)
            b = n
