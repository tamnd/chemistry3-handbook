"""T3, Chapter 8, fig:dgr-what-changed-and-when. Foam, talk, trial and change on one line of time, 1930 to 1972."""

from _t3 import GREY, MARK, RIGHT, WRONG, page, says, tint, words
from _t3_03 import Paper
from _t3_08 import foam, left, tail

from chb.figlib import FULL, figure


@figure("t3-08-what-changed-and-when", size=(FULL, 3.4), kind="graph",
        alt="A line of time from 1930 to 1970. A band for the branched tail begins in the 1930s, grows after the late 1940s and "
            "ends about 1965. Below it a band for foam on rivers lies in the 1950s and the early 1960s. Four marks follow: 1957 a "
            "committee, 1960 a trial, 1964 seventy percent soft, 1965 the end of the hard tail in Britain.")
def views(c):
    page(c, FULL, 3.4)
    f = Paper(c, (0.7, 12.9), (1.35, 8.0), (1930, 1972), (0, 1))
    f.bottom([1930, 1940, 1950, 1960, 1970])
    def at(year, y):
        return (f.at(year, 0)[0], y)
    c.polygon([at(1932, 7.15), at(1947, 7.0), at(1957, 6.5), at(1961, 6.5), at(1964, 7.0), at(1965, 7.15), at(1965, 7.25), at(1964, 7.4), at(1961, 7.9), at(1957, 7.9), at(1947, 7.4), at(1932, 7.25)], fill=tint(WRONG, 0.65), color=WRONG, width=0.8)
    words(c, at(1934, 0)[0], 6.7, "powders with the hard tail", pos="right", colour=WRONG)
    c.polygon([at(1961, 7.15), at(1964, 6.65), at(1971.5, 6.5), at(1971.5, 7.9), at(1965, 7.75), at(1964, 7.55)], fill=tint(RIGHT, 0.65), color=RIGHT, width=0.8, layer=MARK)
    words(c, at(1968.4, 0)[0], 7.2, "soft tail", colour=RIGHT)
    foam(c, at(1950, 0)[0], at(1965, 0)[0], 5.3, lambda x: 0.7, seed=5, n=150, r=(0.08, 0.17))
    words(c, at(1949, 0)[0], 5.6, "foam on rivers", pos="left")
    for year, y, text in ((1957, 2.05, "1957: a committee"), (1960, 2.85, "1960: trials with a softer tail"), (1964, 3.65, "1964: 70 percent have the softer tail"), (1965, 4.45, "from 1965: the hard tail goes out of use")):
        c.segment(at(year, 1.35), at(year, y + 0.2), color=GREY, width=0.9, dash="dotted")
        c.circle(at(year, y), 0.09, fill="ink", color="ink", layer=MARK)
        words(c, at(year, 0)[0] - 0.25, y, text, pos="left")
    says(c, 12.9, 0.35, "claimed in the parliament and in reviews")
