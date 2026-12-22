"""F2, Chapter 12, fig:nbk-worked-well. Your own page from last month."""

from _f2_12 import POOR, hand, page

from chb.figlib import figure


@figure("f2-12-worked-well", size=(3.3, 1.5), kind="drawing",
        alt="A page with seven lines by hand: Tuesday. Separated the mixture. Got the clips out. Added water, filtered it. Added the rest, warmed, worked well. "
            "Salt: 12.6.")
def worked_well(c):
    c.view(0, 8.38, 0, 3.81)
    line = page(c, 0.9, 0.12, 7.4, 3.75, step=0.47)
    for i, s in enumerate(POOR):
        hand(c, 1.3, line(i), s, size="small")
