"""F6, Chapter 8, fig:smo-dream. The ring on paper and the story of the snake on one line of years."""

from _f6_08 import FULL, GREY, SLIP, SOURCE, canvas, figure, say

STORY, PAPER, PARODY, SPEECH = 1862, 1865, 1886, 1890
assert SPEECH - PAPER == 25


@figure("f6-08-error-seen-in-a-dream", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A line of years from 1860 to 1892. About 1862: the evening to which the story points, with a dashed ring. January 1865: the paper on the ring, without a snake. 1886: a parody with six monkeys. 1890: the speech with the snake. A bracket shows 25 years between the paper and the speech.")
def line(c):
    canvas(c, FULL, 1.75)
    at = lambda year: 0.5 + (year - 1860) * 0.387
    y = 2.0
    c.segment((0.3, y), (13.2, y), color="ink", width=1.4)
    for year in range(1860, 1893, 5):
        c.segment((at(year), y - 0.1), (at(year), y + 0.1), color="ink", width=1.0)
        say(c, at(year), y - 0.36, str(year), color=GREY)
    c.circle((at(STORY), y), 0.13, n=30, color=GREY, fill="white", width=1.2, dash="dashed")
    for year, colour in ((PAPER, SOURCE), (PARODY, GREY), (SPEECH, SLIP)):
        c.circle((at(year), y), 0.13, n=30, color=colour, fill=colour, width=1.0)
    c.segment((at(STORY), y - 0.55), (at(STORY), y - 0.75), color=GREY, width=0.7)
    say(c, 0.05, 0.8, ["the evening of the story:", "early in 1862?"], pos="right", color=GREY)
    c.segment((at(PAPER), y + 0.2), (at(PAPER), y + 0.95), color=SOURCE, width=0.8)
    say(c, 0.8, 3.6, ["January 1865: the paper", "on the ring, no snake"], pos="right", color=SOURCE)
    c.segment((at(PARODY), y - 0.55), (at(PARODY), y - 0.75), color=GREY, width=0.7)
    say(c, at(PARODY), 0.8, ["1886: six monkeys", "in a joke"], color=GREY)
    c.segment((at(SPEECH), y + 0.2), (at(SPEECH), y + 0.95), color=SLIP, width=0.8)
    say(c, 13.3, 3.6, ["1890: the speech", "with the snake"], pos="left", color=SLIP)
    c.segment((at(PAPER) + 0.08, 2.6), (at(SPEECH) - 0.08, 2.6), color="ink", width=0.9, arrow="<->")
    say(c, 7.3, 2.93, "25 years")
