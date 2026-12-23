"""E1, Chapter 14, fig:day-eight-foods. Vitamin C in 100 g of eight raw foods.

Numbers: data/E1/food-vitamin-c/extract/vitamin-c.csv (USDA FoodData Central, SR Legacy)."""

import csv

from _e1 import page
from _e1_14 import say

from chb.figlib import FILL, WIDE, figure
from chb.figlib import physics as ph

with open("data/E1/food-vitamin-c/extract/vitamin-c.csv", encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))


@figure("e1-14-lemon-is-not-the-champion", size=(WIDE, 2.9), kind="graph",
        alt="Eight bars for the vitamin C in 100 g. Red pepper 128 mg with samples from 1 to 210, kiwi 93, broccoli 89, strawberry 59, orange 53, lemon juice 39, tomato 14, apple 5.")
def foods(c):
    page(c, WIDE, 2.9)
    f = ph.Frame(c, (0, 220), (0, 8), box=(2.3, 1.25, 10.3, 7.0))
    f.axes("", "", xticks=[0, 50, 100, 150, 200], yticks=[])
    say(c, 6.3, 0.35, "vitamin C in 100 g (mg)")
    for k, r in enumerate(ROWS):
        y, v = 7.5 - k, float(r["mg_per_100_g"])
        lemon = r["food"] == "lemon juice"
        c.path([f(0, y - 0.3), f(v, y - 0.3), f(v, y + 0.3), f(0, y + 0.3)], closed=True, color="#B45309" if lemon else "#1D4ED8", width=0.8,
               fill="#F4C04A" if lemon else "#9DB4E0", layer=FILL)
        say(c, 2.1, f(0, y)[1], r["food"], pos="left")
        end = v
        if r["min"]:
            a, end = float(r["min"]), float(r["max"])
            c.segment(f(a, y), f(end, y), color="ink", width=1.0)
            for x in (a, end):
                c.segment(f(x, y - 0.17), f(x, y + 0.17), color="ink", width=1.0)
        say(c, f(end, y)[0] + 0.2, f(0, y)[1], f"{v:.0f}", pos="right")
