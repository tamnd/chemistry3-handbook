"""T1, Chapter 12, Section 7. The price of a tonne of ammonia and the gas for it, 2020 and 2022, United States."""

from _t1 import page
from _t1_12 import GAS, GREY, prices, rect, tint, words

from chb.figlib import FULL, figure

H, PER = 3.0, 210.0
TABLE = prices()
assert [(round(TABLE[y][0]), round(TABLE[y][1])) for y in (2020, 2022)] == [(235, 59), (1179, 189)]


@figure("t1-12-error-cost-is-price", size=(FULL, H), kind="graph",
        alt="Two grey bars for the price of a tonne of ammonia in the United States: 235 dollars in 2020 and 1179 dollars in 2022. At the bottom of each bar is a red part, the gas for the tonne: 59 dollars in 2020 and 189 in 2022.")
def way(c):
    page(c, FULL, H)
    y0 = 0.95
    for x, year in ((3.0, 2020), (6.6, 2022)):
        price, gas = TABLE[year][0], TABLE[year][1]
        rect(c, x - 0.75, y0, x + 0.75, y0 + price / PER, colour=GREY, fill=tint(GREY, 0.75))
        rect(c, x - 0.75, y0, x + 0.75, y0 + gas / PER, colour=GAS, fill=tint(GAS, 0.62))
        words(c, x, y0 + price / PER + 0.3, f"{price:.0f}")
        words(c, x - 0.85, y0 + gas / PER / 2, f"{gas:.0f}", pos="left", gap=1, colour=GAS)
        words(c, x, y0 - 0.35, str(year))
    c.segment((1.2, y0), (8.2, y0), width=1.0)
    words(c, 0.4, 7.25, "dollars for a tonne", pos="right", gap=0, colour="mutedtext")
    c.path([(7.5, y0 + 0.95), (7.7, y0 + 0.95), (7.7, y0 + 1179 / PER - 0.05), (7.5, y0 + 1179 / PER - 0.05)], color=GREY, width=1.0)
    words(c, 7.95, 3.9, ["the people, the plant,", "and what is left for", "those who sell it"], pos="right", gap=0)
    words(c, 7.95, y0 + 0.42, "the gas", pos="right", gap=0, colour=GAS)
