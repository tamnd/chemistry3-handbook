"""P6, Chapter 13, fig:nei-who-proved. The years from the question to the proof for the sheet."""

from _p6_13 import FULL, GREY, MARK, SMALL, STORE, WAY, page, words
from chb.figlib import figure


@figure("p6-13-who-proved-what", size=(FULL, 2.7), kind="drawing",
        alt="A line of time from 1920 to 1952. 1920 Lenz: the question. 1925 Ising: the row has no change. 1936 Peierls: the sheet "
            "has one. 1941 Kramers and Wannier: at which temperature. 1944 Onsager: the exact count. 1952 Yang: the mean mark.")
def f(c):
    page(c, FULL, 2.7)
    y0 = 3.4
    c.segment((0.5, y0), (13.1, y0), color=STORE, width=1.6, arrow="->")
    for year, who, what, dy in ((1920, "Lenz", "the question", 1), (1925, "Ising", "a row has no change", -1), (1936, "Peierls", "a sheet has one", 1),
                                (1941, "Kramers, Wannier", "where it lies", -1), (1944, "Onsager", "the exact count", 1), (1952, "Yang", "the mean mark", -1)):
        u = 1.2 + (year - 1920) * 0.345
        far = 1.0
        c.segment((u, y0), (u, y0 + dy * far), color=WAY, width=0.9)
        c.circle((u, y0), 0.09, color=WAY, fill=WAY, width=0.4, layer=MARK)
        at = max(1.15, min(u, 12.2))
        if year == 1936:
            at -= 0.5
        if year == 1944:
            at += 0.5
        base = y0 + dy * far + (0.3 if dy > 0 else -1.2)
        words(c, at, base + 0.9, str(year), color=WAY)
        words(c, at, base + 0.45, who, size=SMALL)
        words(c, at, base, what, size=SMALL, color=GREY)
