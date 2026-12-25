"""A3, Chapter 11: history glass."""

from _a3_11 import ANALYTE, INK, RIGHT, lines, page, words
from chb.figlib import FULL, figure


@figure("a3-11-history-glass", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="A line of time from 1900 to 1970. 1906: Cremer sees a voltage at a thin wall of glass. 1909: Haber and Klemensiewicz "
            "show a glass electrode, and Sørensen proposes the pH. 1925: Kerridge builds a small one for blood. 1934: Beckman asks "
            "for a patent on an acidimeter. 1956: Clark tells of an oxygen electrode. 1962: Clark and Lyons add an enzyme.")
def history_glass(c):
    page(c, FULL, 3.0)
    def at(y):
        return 0.7 + 12.0 * (y - 1900) / 70

    c.arrow((0.4, 3.8), (13.2, 3.8), color=INK, width=1.3)
    for y in range(1900, 1971, 10):
        c.segment((at(y), 3.68), (at(y), 3.92), color=INK, width=0.8)
    for y, x, side, rows in ((1906, 2.0, 1, ["Cremer: a voltage", "at a thin glass"]), (1909, 2.6, -1, ["Haber, Klemensiewicz:", "an electrode of glass;", "Sørensen: the pH"]), (1925, 6.1, 1, ["Kerridge: a small one", "for drops of blood"]),
                             (1934, 7.4, -1, ["Beckman: a meter", "for lemon juice"]), (1956, 10.0, 1, ["Clark: oxygen", "through a film"]), (1962, 11.6, -1, ["Clark, Lyons:", "an enzyme on it"])):
        ink = RIGHT if side > 0 else ANALYTE
        top = 5.0 if side > 0 else 2.65
        c.segment((at(y), 3.8), (x, top), color=ink, width=1.0)
        c.circle((at(y), 3.8), 0.13, fill=ink, color=ink, width=0.8, layer=3)
        n = len(rows)
        words(c, x, top + (0.42 * n + 0.25 if side > 0 else -0.25), str(y), ink)
        lines(c, x, top + (0.42 * n - 0.17 if side > 0 else -0.67), rows)
