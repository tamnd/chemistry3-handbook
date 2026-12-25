"""T1, Chapter 12, Section 5. A tonne from two plants at three prices of carbon dioxide. Our round numbers."""

from _t1 import page
from _t1_12 import BILL, CO2, PARTS, PLANT, stack, words

from chb.figlib import FULL, figure

H, MORE, KEPT, PER = 3.3, 84, 1.20, 105.0
BASE = {"A": (sum(PARTS.values()), CO2), "B": (sum(PARTS.values()) + MORE, CO2 - KEPT)}
SUMS = {p: [round(BASE[p][0]) + round(BASE[p][1] * price) for price in (0, 50, 100)] for p in "AB"}
assert SUMS == {"A": [368, 442, 516], "B": [452, 466, 480]}


@figure("t1-12-carbon-with-a-price", size=(FULL, H), kind="graph",
        alt="Three pairs of bars, for a price of 0, 50 and 100 dollars for a tonne of carbon dioxide. Plant A costs 368, 442 and 516 dollars for a tonne of ammonia, with a violet part of 0, 74 and 148. Plant B costs 452, 466 and 480, with a violet part of 0, 14 and 28. At 0 and 50 plant A is cheaper, at 100 plant B.")
def way(c):
    page(c, FULL, H)
    y0 = 1.55
    for k, price in enumerate((0, 50, 100)):
        for p, dx in (("A", 0), ("B", 1.5)):
            x = 1.75 + 4.4 * k + dx
            base, out = BASE[p]
            bill = out * price
            top = stack(c, x, y0, 1.15, PER, [(base, PLANT, f"{base:.0f}"), *([(bill, BILL, f"{bill:.0f}" if bill > 50 else "")] if price else [])])
            words(c, x, top + 0.3, str(SUMS[p][k]))
            if 0 < bill < 50:
                words(c, x + 0.62, y0 + (base + bill / 2) / PER, f"{bill:.0f}", pos="right", gap=1, colour=BILL)
            words(c, x, y0 - 0.32, p)
        words(c, 2.5 + 4.4 * k, 0.6, ("no price" if not price else f"{price} dollars"), colour="mutedtext")
    c.segment((0.6, y0), (13.0, y0), width=1.0)
    words(c, 0.5, 7.7, "dollars for a tonne of ammonia", pos="right", colour="mutedtext")
    words(c, 8.0, 7.7, "bill for the carbon dioxide", pos="right", colour=BILL)
