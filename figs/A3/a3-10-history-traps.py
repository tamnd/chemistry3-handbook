"""A3, Chapter 10: history traps."""

from _a3_10 import ANALYTE, INK, LIGHT, METAL, lines, page
from chb.figlib import FULL, figure


@figure("a3-10-history-traps", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A line of time from 1940 to 2005. 1946 Stephens proposes the race. 1953 Paul and Steinwedel write about four rods. "
            "1968 Dole sprays charged drops. 1973 Mamyrin builds a mirror. 1984 Yamashita and Fenn, and the group of Gall, join "
            "spray and mass spectrometer. 1989 a Nobel Prize for Paul. 2002 a Nobel Prize for Fenn.")
def history_traps(c):
    page(c, FULL, 2.6)
    at = lambda y: 0.7 + 12.0 * (y - 1942) / 62
    c.arrow((0.3, 3.3), (13.2, 3.3), color=INK, width=1.4)
    for y, t, up, far in ((1946, ["1946", "Stephens:", "the race"], 1, 0), (1953, ["1953", "Paul, Steinwedel:", "four rods"], -1, 0), (1968, ["1968", "Dole: a spray of", "charged drops"], 1, 0),
                          (1973, ["1973", "Mamyrin:", "the mirror"], -1, 0), (1984, ["1984", "Yamashita, Fenn; Gall:", "spray and analyser"], 1, 0), (1989, ["1989", "Nobel Prize", "for Paul"], -1, 0),
                          (2002, ["2002", "Nobel Prize", "for Fenn"], 1, 0)):
        x = at(y)
        c.segment((x, 3.3), (x, 3.3 + 0.7 * up), color=METAL, width=1.0)
        c.circle((x, 3.3), 0.11, fill=ANALYTE if "Nobel" not in t[1] else LIGHT, color=INK, width=0.7, layer=3)
        lines(c, x, 3.3 + (1.95 if up > 0 else -1.0), t, down=0.45)
