"""T1, Chapter 12, first page. Five bars and nothing else: the price of a short ton of ammonia at the coast of the Gulf of Mexico, from
the Mineral Commodity Summaries 2025 of the U.S. Geological Survey (refs/usgsnitrogen2025.yaml). 2024 is an estimate of the source."""

from _t1 import page
from _t1_12 import MASS, rect, tint, words

from chb.figlib import FULL, figure

H = 2.7
BARS = {2020: 213, 2021: 578, 2022: 1070, 2023: 470, 2024: 440}


@figure("t1-12-opening-five-bars", size=(FULL, H), kind="graph",
        alt="Five upright bars for the years 2020 to 2024 with the price of a short ton of ammonia in dollars: 213, 578, 1070, 470 and 440. The bar of 2022 is five times as high as the one of 2020.")
def way(c):
    page(c, FULL, H)
    y0, per_cm = 0.75, 215
    for k, (year, price) in enumerate(BARS.items()):
        x = 2.0 + 2.36 * k
        top = y0 + price / per_cm
        rect(c, x - 0.75, y0, x + 0.75, top, colour=MASS, fill=tint(MASS, 0.6))
        words(c, x, top + 0.28, f"{price}")
        words(c, x, 0.4, f"{year}")
    c.segment((0.7, y0), (12.8, y0), width=1.0)
    words(c, 0.6, 6.45, "dollars for a short ton of ammonia", pos="right", colour="mutedtext")
