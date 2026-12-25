"""T1, Chapter 12, Section 1. A tonne of ammonia taken apart, in our round numbers (docs/plan/volumes/T1.md, Section 5.12). The gas becomes
four times as dear, and the other parts stay."""

from _t1 import page
from _t1_12 import GAS, GREY, PARTS, PEOPLE, PLANT, stack, words

from chb.figlib import FULL, figure

H = 3.3


@figure("t1-12-bar-of-a-tonne", size=(FULL, H), kind="graph",
        alt="Two bars of money for a tonne of ammonia. The left one has 150 dollars for gas, 50 for people and repairs and 168 for the plant, together 368. In the right one the gas is four times as dear, 600 dollars, the other two parts have the same height as before, and the sum is 818.")
def way(c):
    page(c, FULL, H)
    y0, per_cm, w = 0.95, 125, 2.3
    tops = []
    for x, times, title in ((4.6, 1, "gas at 5 dollars for a GJ"), (9.6, 4, "gas at 20 dollars for a GJ")):
        parts = [(PARTS["plant"], PLANT, f"{PARTS['plant']:.0f}"), (PARTS["people"], PEOPLE, f"{PARTS['people']:.0f}"),
                 (times * PARTS["gas"], GAS, f"{times * PARTS['gas']:.0f}")]
        top = stack(c, x, y0, w, per_cm, parts, least=0.3)
        tops.append((x, top))
        words(c, x, top + 0.3, f"{sum(p[0] for p in parts):.0f} dollars")
        words(c, x, 0.5, title)
    c.segment((2.6, y0), (11.6, y0), width=1.0)
    a, b = PARTS["plant"] / per_cm, (PARTS["plant"] + PARTS["people"]) / per_cm
    for h in (a, b):
        c.segment((4.6 + w / 2, y0 + h), (9.6 - w / 2, y0 + h), color=GREY, width=0.6)
    for y, name, col in ((y0 + a / 2, "plant", PLANT), (y0 + (a + b) / 2, ["people,", "repairs"], PEOPLE), (y0 + b + 0.6, "gas", GAS)):
        words(c, 3.2, y, name, pos="left", colour=col, line=0.36)
    words(c, 7.1, y0 + b / 2, ["these two", "stay"], colour="mutedtext")
