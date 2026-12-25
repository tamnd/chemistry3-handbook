"""T1, Chapter 12, Section 6. The table of the lab as two pictures with one scale: ammonia in the United States with the gas inside it,
and the same 30 GJ of gas in the European Union."""

from _t1 import page
from _t1_12 import GAS, GREY, plot, prices, rect, thousands, tint, words

from chb.figlib import FULL, figure

H = 3.3
TABLE = prices()


@figure("t1-12-data-prices", size=(FULL, H), kind="graph",
        alt="Two bar graphs with the years 2015 to 2025 and one scale from 0 to 1200. On the left stand grey bars for a tonne of ammonia in the United States, in dollars: 530, 294, 272, 310, 256, 235, 637, 1179, 518, 485 and 496. Inside the bars from 2019 on stand red ones for 30 GJ of gas: 74, 59, 117, 189, 74, 60 and 98. On the right stand red bars for 30 GJ of gas in the European Union, in euros: 193, 153, 165, 201, 158, 116, 289, 772, 397, 296 and 317.")
def way(c):
    page(c, FULL, H)
    for x0, title, sub, col in ((1.2, "United States, dollars", "ammonia, and in it the gas", 0), (8.0, "European Union, euros", "30 GJ of gas", 2)):
        at = plot(c, (x0, 0.95, x0 + 5.2, 6.2), (2014.4, 2025.6), (0, 1200), range(2015, 2026), range(0, 1201, 200), grid=False,
                  tick=lambda u: str(u) if u in (2015, 2020, 2025) else "", ytick=thousands, over=0.15)
        for v in range(200, 1201, 200):
            c.segment(at(2014.4, v), at(2025.6, v), color="light", width=0.6)
        words(c, x0 - 0.7, 7.75, title, pos="right", gap=0)
        words(c, x0 - 0.7, 7.2, sub, pos="right", gap=0, colour="mutedtext")
        for year, row in TABLE.items():
            bars = [(row[0], GREY), (row[1], GAS)] if col == 0 else [(row[2], GAS)]
            for v, colour in bars:
                if v is not None:
                    p, q = at(year - 0.36, 0), at(year + 0.36, v)
                    rect(c, p[0], p[1], q[0], q[1], colour=colour, width=0.8, fill=tint(colour, 0.62))
        v = TABLE[2022][col]
        p = at(2022, v)
        words(c, p[0] - 0.55, p[1] - 0.12, f"{v:.0f}", halo=True)
