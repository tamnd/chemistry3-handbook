"""T2, Chapter 9, fig:dst-two-towers-share-heat. The condenser of a tower at 3 bar is the boiler of a tower at 1 bar."""

from _t2_09 import FEED, FULL, HEAT, LIQUID, VAPOUR, boiling_pressure, feeds, flux, page, rect, tower, words

from chb.figlib import figure

assert abs(boiling_pressure(120 + 273.15, "benzene") - 3) < 0.05


@figure("t2-09-two-towers-share-heat", size=(FULL, 3.4), kind="drawing",
        alt="Two towers, each with its own feed. Fresh heat goes into the boiler of the first tower at 3 bar. Its vapour leaves the top at 120 "
            "degrees and gives its heat to a box that is also the boiler of the second tower at 1 bar and 109 degrees. The second tower "
            "gives its heat to cold water.")
def views(c):
    page(c, FULL, 3.4)
    y, w, h = 2.1, 1.3, 4.6
    for x, bar in ((2.2, "3 bar"), (8.6, "1 bar")):
        v = tower(c, x, y, w, h, 8, vapours=False, drop=False, chan=0.16)
        feeds(c, x, v[4] + 0.25, 0.9)
        words(c, x - 1.0, v[4] + 0.25, ["half of", "the feed"], pos="left", colour=FEED)
        words(c, x + w / 2, 7.95, bar)
    for m, t in ((2.85, "boiler"),):
        rect(c, m - 0.8, 0.95, m + 0.8, 1.5, fill=LIQUID, k=0.75, width=1.2)
        words(c, m, 1.22, t)
        flux(c, (m - 1.9, 1.22), (m - 0.9, 1.22), "heat")
        words(c, m - 1.55, 0.7, "fresh heat", colour=HEAT)
        c.segment((m, 1.84), (m, 1.5), color=LIQUID, width=1.8)
    rect(c, 5.3, 0.75, 7.4, 1.7, fill=HEAT, k=0.85, width=1.4)
    words(c, 6.35, 1.22, ["condenser", "and boiler"])
    c.path([(2.85, 6.96), (2.85, 7.3), (5.8, 7.3), (5.8, 1.7)], color=VAPOUR, width=1.8, arrow="->")
    words(c, 5.95, 3.3, ["120 °C", "gives heat"], pos="right", colour=VAPOUR)
    c.path([(7.4, 1.22), (9.25, 1.22), (9.25, 1.84)], color=VAPOUR, width=1.8, arrow="->")
    words(c, 9.5, 1.2, "109 °C, takes heat", pos="right", colour=VAPOUR)
    c.path([(9.25, 6.96), (9.25, 7.3), (10.9, 7.3)], color=VAPOUR, width=1.8, arrow="->")
    rect(c, 10.9, 7.0, 12.7, 7.6, fill=VAPOUR, k=0.85, width=1.2)
    words(c, 11.8, 7.3, "condenser")
    flux(c, (11.8, 6.95), (11.8, 5.9), "heat")
    words(c, 11.8, 5.55, ["82 °C, into", "cold water"], colour=HEAT)
