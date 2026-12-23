"""S14, Chapter 2, fig:giv-slide-and-snap. The upper layers move by one ion, and plus stands above plus."""

from _s14_02 import MARK, PULL, PUSH, STRUT, ion, page

from chb.figlib import FULL, figure

D = 0.74


@figure("s14-02-slide-and-snap", size=(FULL, 1.85), kind="crystal",
        alt="Four rows of ions in three moments. First each plus of the upper half stands over a minus, and a blow comes from the left. Then the upper half has moved by one ion: "
            "plus stands over plus and minus over minus, and arrows push the halves apart. Last, the two halves are apart, with flat faces.")
def slide_and_snap(c):
    page(c, FULL, 1.85)
    for k, words in enumerate(("before the blow", "one place farther", "two flat faces")):
        x0, y0 = 0.62 + 4.5 * k, 1.35
        side, lift = (D if k else 0.0), (0.0, 0.28, 0.6)[k]
        for row in range(4):
            top = row > 1
            for j in range(4):
                plus = (row + j) % 2 == 0
                ion(c, x0 + D * j + (side if top else 0), y0 + D * row + (lift if top else 0), plus, 0.24 if plus else 0.33)
        if k == 0:
            c.arrow((0.05, y0 + 3.62 * D), (1.25, y0 + 3.62 * D), color=MARK, width=2.4)
            for j in range(4):
                c.segment((x0 + D * j, y0 + D + 0.26), (x0 + D * j, y0 + 2 * D - 0.26), color=PULL, width=1.6)
        if k == 1:
            m = y0 + 1.5 * D + lift / 2
            for j in range(4):
                x = x0 + D * (j + 0.5)
                c.arrow((x, m + 0.06), (x, m + 0.5), color=PUSH, width=1.5)
                c.arrow((x, m - 0.06), (x, m - 0.5), color=PUSH, width=1.5)
        c.text((x0 + 1.5 * D + side / 2, 0.35), STRUT + words)
