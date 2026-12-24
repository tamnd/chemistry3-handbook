"""T1, Chapter 12, Section 1. Eleven years: the price of ammonia at the top, the price of 30 GJ of gas below. Data: data/T1/ammonia-and-gas
(U.S. Geological Survey, public domain; Eurostat, CC BY 4.0)."""

from _t1 import page
from _t1_12 import GAS, GREY, MASS, dot, plot, prices, thousands, words

from chb.figlib import FULL, figure

H = 3.6


@figure("t1-12-gas-and-ammonia", size=(FULL, H), kind="graph",
        alt="Two graphs one above the other, with the years 2015 to 2025. At the top the price of a tonne of ammonia in the United States falls from 530 dollars to about 240 in 2020, rises to 1179 in 2022 and falls to about 500. Below, 30 GJ of gas in the European Union cost 100 to 200 euros until 2020, 772 in 2022 and about 300 after that. In the United States they cost between 59 and 189 dollars from 2019 to 2025. The highest point is in the same year.")
def way(c):
    page(c, FULL, H)
    data = prices()
    years = list(data)
    up = plot(c, (1.5, 5.15, 11.2, 8.2), (2014.6, 2025.4), (0, 1250), years, (0, 400, 800, 1200), "", "one tonne of ammonia, dollars", True,
              tick=lambda y: "", ytick=thousands)
    low = plot(c, (1.5, 1.15, 11.2, 3.85), (2014.6, 2025.4), (0, 850), years, (0, 200, 400, 600, 800), "", "30 GJ of gas, dollars or euros", True)
    c.curve([up(y, data[y][0]) for y in years], color=MASS, width=1.8)
    for y in years:
        dot(c, up(y, data[y][0]), MASS)
    c.curve([low(y, data[y][2]) for y in years], color=GAS, width=1.8)
    us = [y for y in years if data[y][1] is not None]
    c.curve([low(y, data[y][1]) for y in us], color=GREY, width=1.8)
    for y in years:
        dot(c, low(y, data[y][2]), GAS)
    for y in us:
        dot(c, low(y, data[y][1]), GREY, fill="white")
    p, q, r = up(2022, data[2022][0]), low(2022, data[2022][2]), low(2022, data[2022][1])
    words(c, p[0] + 0.2, p[1], "1179", pos="right")
    words(c, q[0] + 0.2, q[1], "772", pos="right", colour=GAS)
    words(c, r[0], r[1] + 0.3, "189", colour="mutedtext")
    words(c, 11.35, up(2025, data[2025][0])[1], ["United", "States"], pos="right", colour=MASS, line=0.36)
    words(c, 11.35, low(2025, data[2025][2])[1] + 0.1, ["European", "Union"], pos="right", colour=GAS, line=0.36)
    words(c, 11.35, low(2025, data[2025][1])[1] - 0.1, ["United", "States"], pos="right", colour="mutedtext", line=0.36)
