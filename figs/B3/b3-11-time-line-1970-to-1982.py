"""B3, Chapter 11, fig:gtl-time-line. Seven stations from 1970 to 1982: above the line what was made, below it what people agreed on. The years are from the pages that the chapter cites."""

from _b3 import DNA, EDGE, page, tint
from _b3_01 import lines, words
from chb.figlib import FULL, figure

TALK = "#B45309"
ABOVE = ((1970, 1.35, ["scissors", "with a word"]), (1972, 4.0, ["a ring from", "two sources"]), (1973, 6.45, ["copied in", "\\emph{E. coli}"]), (1978, 9.3, ["insulin from", "bacteria"]), (1982, 12.2, ["this insulin", "is sold"]))
BELOW = ((1974, 4.6, ["a call", "to wait"]), (1975, 7.3, ["Asilomar:", "140 people talk"]))


@figure("b3-11-time-line-1970-to-1982", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="A line of time from 1970 to 1982. Above it: scissors with a word 1970, a ring from two sources 1972, copied in E. coli 1973, insulin from bacteria 1978, this insulin is sold 1982. Below it: a call to wait 1974, and the meeting at Asilomar 1975.")
def time_line(c):
    page(c, FULL, 2.3)
    y = 2.55
    def at(year):
        return 0.9 + (year - 1970) * 0.95
    c.polygon([(0.2, y), (13.3, y), (13.3, 5.0), (0.2, 5.0)], fill=tint(DNA, 0.93), color=None)
    c.polygon([(0.2, y), (13.3, y), (13.3, 0.55), (0.2, 0.55)], fill=tint(TALK, 0.92), color=None)
    c.arrow((0.2, y), (13.4, y), color=EDGE, width=1.4)
    words(c, 0.3, 5.35, "what was made", "right", DNA)
    words(c, 0.3, 0.22, "what people agreed on", "right", TALK)
    for ink, part, d in ((DNA, ABOVE, 1), (TALK, BELOW, -1)):
        for year, x, text in part:
            c.segment((at(year), y), (x, y + d * 0.62), color=ink, width=1.2)
            c.circle((at(year), y), 0.11, fill=ink, color="white", width=0.6)
            words(c, x, y + (1.85 if d > 0 else -0.87), str(year), colour=ink)
            lines(c, x, y + (1.4 if d > 0 else -1.3), text)
