"""T1, Chapter 7, the first page. A gas cartridge in three views."""

from _t1 import page, words
from _t1_07 import GREY, WATER, X, Y, cartridge, lens, rect, rows_of, scattered, tint
from _t1_08 import dot, panel

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.6


@figure("t1-07-three-views-cartridge", size=(FULL, H), kind="three-views",
        alt="Three panels. What you hold: a flat round gas cartridge with a valve on top. What the molecules do: propane in red and butane in grey lie close together at the bottom, half of each, and above them fly a few molecules, most of them propane. What you will read: a lens in a plane of pressure against the share of propane, with one point in it and a level line through the point.")
def way(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 4.35, "What you hold"), (4.6, 8.7, "What the molecules do"), (8.95, 13.3, "What you will read")):
        panel(c, x0, 0.15, x1, 5.75)
        words(c, (x0 + x1) / 2, 6.2, t)
    top = cartridge(c, 2.25, 1.4, 1.45)
    c.segment((2.25, top), (2.25, top + 0.12), width=2.0)
    words(c, 2.25, 0.75, "a liquid and its vapour", colour=GREY)
    rect(c, 4.85, 0.95, 8.45, 5.4, width=1.2, fill="white")
    rect(c, 4.85, 0.95, 8.45, 2.35, colour=None, fill=tint(WATER, 0.88))
    c.segment((4.85, 2.35), (8.45, 2.35), color=WATER, width=1.0)
    rows_of(c, 4.95, 1.0, 8.35, 2.3, "PB" * 8, 4, r=0.11, seed=4)
    scattered(c, 4.95, 2.5, 8.35, 5.3, "PPPPB", r=0.11, seed=8, apart=0.3)
    pt.not_to_scale(c, (6.65, 0.5))
    at = lens(c, (9.55, 1.35, 12.9, 4.75), ylim=(1.5, 9), xticks=(0, 1), yticks=())
    c.segment(at(X, 4.2), at(Y, 4.2), color="ink", width=1.2)
    dot(c, at(0.5, 4.2), "ink", 0.11)
