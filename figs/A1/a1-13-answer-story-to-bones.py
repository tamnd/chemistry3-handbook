"""A1, Chapter 13, fig:ubg-answer-bones. The bones of the nitrate in a well: two with a number and four with a question mark."""

import math

from _a1_13 import END, GLASS, STRUT, WRONG, bone, page, spine
from chb.figlib import FULL, figure

H = 2.45
READ, PIP = 2 / math.sqrt(2) / math.sqrt(2) / 42 * 100, 0.05 / math.sqrt(3) / 10 * 100
assert (f"{READ:.1f}", f"{PIP:.1f}") == ("2.4", "0.3")


@figure("a1-13-answer-story-to-bones", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A long arrow leads to the box nitrate in the well. Six bones end on it. The two readings have 2.4 percent and the pipette 0.3 percent. The place and the day, the two days in the car, the nitrate tablet and the line have a question mark.")
def story(c):
    page(c, FULL, H)
    y = 3.1
    spine(c, 0.3, 10.7, y, ("nitrate", "in the well"))
    for x, up, name, words, colour in ((3.1, True, "place and day", "?", WRONG), (6.4, True, "days in the car", "?", WRONG), (9.8, True, "two readings", "2.4 %", END),
                                       (3.1, False, "nitrate tablet", "?", WRONG), (6.4, False, "the line", "?", WRONG), (9.8, False, "pipette", "0.3 %", GLASS)):
        bone(c, x, y, name, colour, up=up, high=1.85, wide=2.75, dash=words == "?")
        c.text((x - 0.65, y + (1 if up else -1) * 0.95), STRUT + words.replace("%", r"\%"), pos="left", color=colour)
