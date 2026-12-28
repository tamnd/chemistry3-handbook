"""T6, Chapter 12, Section 12.2. What stays in the water when a crowd uses it."""

# names
from _t6 import GREY, LINE, TANK, WRONG, mark, page, plot, says, tint, under, words
from _t6_12 import CS

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-12-take-up-and-need", size=(FULL, H), kind="graph",
        alt="Oxygen left in the water against its use in the tank. A straight line falls from 8.3 milligrams for each litre at no use to zero at a use of 1494 milligrams for each litre and hour. To the right of that point the water stays empty.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 12.4, 5.7), (0, 2000), (0, 9), (0, 300, 600, 900, 1200, 1500, 1800), (0, 2, 4, 6, 8), xlabel="use in the tank, mg in each litre and hour", ylabel="oxygen left in the water, mg/L", tick=lambda v: f"{v:,}" if v > 9999 else str(v))
    most = 3600 * 0.05 * CS
    under(c, at, lambda q: CS * (1 - q / most), 0, most, TANK, share=0.88)
    c.path([at(0, CS), at(most, 0), at(1980, 0)], color=TANK, width=2.4)
    for q in (0, 300, 600, 900, 1200):
        mark(c, *at(q, CS - q / 180), colour=TANK)
        words(c, at(q, 0)[0] + 0.15, at(0, CS - q / 180)[1] + 0.22, f"{CS - q / 180:.1f}", pos="right")
    c.segment(at(most, 0), at(most, 3.6), color=WRONG, width=1.2, dash="dashed")
    words(c, at(1510, 0)[0], at(0, 5.0)[1], ["1494 is the most", "that goes in", "with this stone"], colour=WRONG)
    words(c, at(1760, 0)[0], at(0, 1.0)[1], ["here the water", "is empty"])
    says(c, 13.35, 0.2, r"computed for $k_\mathrm{m}a$ = 0.05 1/s and 8.3 mg/L at the skin")
