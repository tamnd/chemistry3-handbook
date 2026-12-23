"""E1, Chapter 5, fig:tea-near-21. Strength and yield of one coffee against the mass of water, from the strengths of Liang and co-authors 2021."""

from _e1_05 import AMBER, HARD, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = {5: 4.07, 12: 1.65, 15: 1.36, 20: 0.95, 25: 0.75}          # grams of water for one gram of coffee, and the strength in percent
YIELD = {r: s * r / (1 - s / 100) for r, s in DATA.items()}       # all of the water counts, that in the wet powder too
assert [round(y, 1) for y in YIELD.values()] == [21.2, 20.1, 20.7, 19.2, 18.9], YIELD


@figure("e1-05-yield-stays-near-21", size=(FULL, 2.3), kind="graph", panels=2,
        alt="Two graphs against grams of water for one gram of coffee, from 5 to 25. Left the strength falls from 4.1 to 0.8 percent. Right the yield stays between 19 and 21 percent.")
def stays(left, right):
    for c, top, ticks, values, words, colour in ((left, 5, range(6), DATA, "strength in percent", HARD), (right, 25, range(0, 26, 5), YIELD, "yield in percent", AMBER)):
        c.view(0, 6.4, 0, 5.7)
        f = ph.Frame(c, (0, 27), (0, top), box=(0.9, 1.35, 6.2, 5.0))
        f.axes("", "", xticks=(5, 10, 15, 20, 25), yticks=ticks)
        say(c, 1.05, 5.45, words, pos="right")
        say(c, 3.5, 0.45, "grams of water for 1 g of coffee")
        c.path([f(r, v) for r, v in values.items()], color=colour, width=1.0, dash="dashed")
        for r, v in values.items():
            c.circle(f(r, v), 0.1, color=colour, width=0.8, fill=colour)
