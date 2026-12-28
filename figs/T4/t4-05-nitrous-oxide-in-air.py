"""T4, Chapter 5: nitrous oxide in the air"""

from _t4_05 import data, figure, FULL, GONE, page, plot, says, words, works

H = 2.6


@figure("t4-05-nitrous-oxide-in-air", size=(FULL, H), kind="graph", aspect="auto",
        alt="Nitrous oxide in the air from 316.4 parts per thousand million in 2001 to 338.9 in 2025. The line gets a little steeper. The scale begins at 310.")
def f(c):
    page(c, FULL, H)
    rows = [(int(r["year"]), float(r["nitrous_oxide_ppb"])) for r in data("T4", "nitrous-oxide-air", "extract", "air.csv")]
    got = dict(rows)
    assert [round(got[y], 1) for y in (2001, 2025)] == [316.4, 338.9]
    at = plot(c, (1.4, 1.7, 12.6, 5.6), (2000, 2026), (310, 345), (2001, 2005, 2010, 2015, 2020, 2025), (310, 320, 330, 340), "year", ["nitrous oxide, parts per thousand million"][0])
    c.path([at(*p) for p in rows], color=GONE, width=1.6)
    for p in rows:
        c.circle(at(*p), 0.08, color=GONE, width=0.8, fill=GONE)
    words(c, *at(2002, 320), "2001: 316.4")
    words(c, *at(2023, 341.5), "2025: 338.9", pos="left")
    words(c, *at(2013, 315), "270 before the time of the works", pos="right", colour="mutedtext")
    says(c, 13.3, 0.3, "measured, mean of the world")
