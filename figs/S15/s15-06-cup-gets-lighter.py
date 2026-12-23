"""S15, Chapter 6, fig:lou-cup-gets-lighter. An open cup with vinegar and soda on a scale, before and after."""

from _s15 import MARK, open_cup, page, pocket_scale, spoon
from _s15_06 import M

from chb.figlib import FULL, figure

GAS = 5.0 / M["NaHCO3"] * M["CO2"]
assert f"{GAS:.1f}" == "2.6" and f"{118.0 - GAS:.1f}" == "115.4"


@figure("s15-06-cup-gets-lighter", size=(FULL, 1.95), kind="drawing",
        alt="Left, before: a scale carries an open cup with vinegar and a spoon with baking soda, and shows 118.0 g. Right, after: the same cup, with the empty spoon, and the scale shows 115.4 g. "
            "Between them an arrow with the words 2.6 g less.")
def f(c):
    page(c, FULL, 1.95)
    for x, words, name, full in ((2.9, "118.0 g", "before", True), (10.6, "115.4 g", "after", False)):
        y = pocket_scale(c, x, 0.75, words, 5.0)
        open_cup(c, x - 0.95, y, 2.6, 1.5, 0.45)
        spoon(c, x + 0.95, y + 0.28, 1.9, full)
        c.text((x, 0.35), name)
    for u, v in ((9.2, 2.35), (9.65, 2.28), (10.05, 2.36)):
        c.circle((u, v), 0.07, n=16, width=0.5, fill="white")
    c.arrow((5.7, 2.3), (7.8, 2.3), color=MARK, width=1.4)
    c.text((6.75, 2.65), "2.6 g less", color=MARK)
    c.text((6.75, 1.9), "a gas has left", color="mutedtext")
