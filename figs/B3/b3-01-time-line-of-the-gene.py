"""B3, Chapter 1, fig:tfp-time-line. Eight stations from 1866 to 1953. The years are from the pages that the chapter cites."""

from _b3 import DNA, EDGE, page, tint
from _b3_01 import lines, words
from chb.figlib import FULL, figure

IDEA, BOTH = "#B45309", "#0F6868"
ABOVE = ((1866, ["Mendel:", "units that do", "not mix"], 0), (1909, ["Johannsen:", "the word", "\\emph{gene}"], 0), (1936, ["Wrinch:", "genes are", "protein"], -0.75))
BELOW = ((1869, ["Miescher:", "nuclein"], 0.35), (1910, ["Levene: four units,", "again and again"], 0))


@figure("b3-01-time-line-of-the-gene", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A line of time from 1860 to 1960. Above it Mendel 1866, Johannsen 1909 and Wrinch 1936. Below it Miescher 1869 and Levene about 1910. The two sides meet in 1944, and the blender of 1952 and the helix of 1953 follow.")
def time_line(c):
    page(c, FULL, 2.6)
    def at(year):
        return 0.5 + (year - 1860) * 0.1255
    y = 3.3
    c.polygon([(0.2, y), (at(1944), y), (at(1944), 5.9), (0.2, 5.9)], fill=tint(IDEA, 0.93), color=None)
    c.polygon([(0.2, y), (at(1944), y), (at(1944), 0.7), (0.2, 0.7)], fill=tint(DNA, 0.93), color=None)
    c.polygon([(at(1944), 0.7), (13.4, 0.7), (13.4, 5.9), (at(1944), 5.9)], fill=tint(BOTH, 0.9), color=None)
    c.arrow((0.2, y), (13.45, y), color=EDGE, width=1.4)
    words(c, 0.35, 6.2, "the gene as an idea", "right", IDEA)
    words(c, 0.35, 0.35, "DNA as a substance", "right", DNA)
    words(c, 13.35, 6.2, "one story", "left", BOTH)
    for year, rows, d in ABOVE:
        x = at(year)
        c.segment((x, y), (x, y + 0.5), color=IDEA, width=1.2)
        c.circle((x, y), 0.1, fill=IDEA, color="white", width=0.6)
        lines(c, x + d * 0.6, y + 2.05, [str(year), *rows], colour="ink")
    for year, rows, d in BELOW:
        x = at(year)
        c.segment((x, y), (x, y - 0.5), color=DNA, width=1.2)
        c.circle((x, y), 0.1, fill=DNA, color="white", width=0.6)
        lines(c, x + d, y - 0.8, [str(year) if year != 1910 else "about 1910", *rows])
    for year, rows, x, up in ((1944, ["1944", "enzymes", "ask"], 11.35, 1), (1952, ["1952", "blender"], 11.75, -1), (1953, ["1953", "helix"], 12.75, 1)):
        p = at(year)
        v = y + 0.95 if up > 0 else y - 0.95
        c.segment((p, y), (x, v), color=BOTH, width=1.2)
        c.circle((p, y), 0.1, fill=BOTH, color="white", width=0.6)
        lines(c, x, v + 0.42 * (len(rows) - 1) + 0.25 if up > 0 else v - 0.25, rows)
