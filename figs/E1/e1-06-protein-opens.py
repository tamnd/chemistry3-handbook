"""E1, Chapter 6, fig:pan-opens. Proteins of egg white: folded balls when it is cold, open chains that catch each other when it is hot."""

from _e1 import WATER, page
from _e1_06 import CHAIN, HOLD, HOT, OILY, chain, folded, quad, tint, wavy

from chb.figlib import BACK, FULL, figure

BALLS = ((1.0, 3.75, 0), (2.8, 3.95, 70), (4.55, 3.65, 140), (1.9, 2.3, 200), (3.75, 2.15, 30), (5.2, 2.0, 100))


@figure("e1-06-protein-opens", size=(FULL, 2.3), kind="particles",
        alt="Left raw egg white: six small tangles apart from each other in water. Each has dark dots at its outside and brown dots in its middle. An "
            "arrow with the word heat leads to the right: there long open chains with dark and brown dots cross and touch, and they form a net.")
def opens(c):
    page(c, FULL, 2.3)
    for x in (0.0, 7.4):
        quad(c, x, 1.15, x + 6.05, 4.95, color=WATER, width=0.7, fill=tint(WATER, 0.88), layer=BACK)
    for x, y, turn in BALLS:
        folded(c, (x, y), 0.7, turn)
    c.arrow((6.2, 3.05), (7.25, 3.05), color=HOT, width=2.4)
    c.text((6.72, 3.4), "heat", pos="center", color=HOT)
    for k in range(5):
        pts = wavy(7.55, 13.3, 1.65 + 0.68 * k, 0.34, 2.3 + 0.35 * (k % 3), 2.2 * k, 120)
        chain(c, pts, [(pts[i], "oily" if (i // 7 + k) % 3 == 0 else "hold") for i in range(3 + k, 120, 7)], 0.07, 1.4)
    c.text((3.0, 5.35), "raw: each chain is a ball", pos="center")
    c.text((10.4, 5.35), "cooked: open chains, a net", pos="center")
    c.circle((1.0, 0.6), 0.08, fill=HOLD, color=HOLD, width=0.3)
    c.text((1.1, 0.6), "holds on to water and ions", pos="right")
    c.circle((6.4, 0.6), 0.08, fill=OILY, color=OILY, width=0.3)
    c.text((6.5, 0.6), "like oil", pos="right")
    c.segment((8.9, 0.6), (9.6, 0.6), color=CHAIN, width=1.6)
    c.text((9.7, 0.6), "the chain", pos="right")
