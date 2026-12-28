"""T6, Chapter 8, Section 1. The table of the ten bags, with a bar for each product."""

from _t6 import A, GREY, page, rect, says, tint, words
from _t6_08 import BAG, E_PULSE, FULL, LEFT, PART, TIME, figure, same

H = 3.0
ROWS = [i for i in TIME if E_PULSE[i]]
same(sum(PART), 0.212, 3)
same((PART[1] + PART[2]) / sum(PART), 0.74, 2)


@figure("t6-08-sum-in-a-table", size=(FULL, H), kind="drawing",
        alt="A table with one row for each minute from one to eight. The columns are the time, the share E, the A that is left in such a bag, and the product of the two with a bar. The products are 0.082, 0.075, 0.033, 0.014, 0.005, 0.002, 0.001 and 0.000. The sum is 0.212. The first two rows have by far the longest bars.")
def way(c):
    page(c, FULL, H)
    for x, a, b in ((1.0, "time", "in min"), (3.1, "share", "$E\\,\\Delta t$"), (5.4, "A left", "$\\mathrm{e}^{-0.6\\,t}$"), (7.6, "part", "product")):
        words(c, x, 7.2, a)
        words(c, x, 6.75, b, colour="mutedtext")
    c.segment((0.3, 6.42), (13.1, 6.42), color="ink", width=1.0)
    rect(c, 0.3, 5.32, 13.1, 6.38, colour=None, width=0, fill=tint(BAG, 0.88))
    for k, i in enumerate(ROWS):
        y = 6.12 - 0.54 * k
        words(c, 1.0, y, str(i))
        words(c, 3.1, y, f"{E_PULSE[i]:.3f}")
        words(c, 5.4, y, f"{LEFT[i]:.3f}")
        words(c, 7.6, y, f"{PART[i]:.3f}")
        rect(c, 8.6, y - 0.16, 8.6 + 48 * PART[i], y + 0.16, colour=A, width=0.8, fill=tint(A, 0.6))
    c.segment((0.3, 2.0), (13.1, 2.0), color="ink", width=1.0)
    words(c, 3.1, 1.65, f"{sum(E_PULSE):.3f}")
    words(c, 7.6, 1.65, f"{sum(PART):.3f}")
    words(c, 1.0, 1.65, "sum")
    words(c, 8.7, 1.65, r"21 of 100 are left", pos="right", colour=GREY)
    words(c, 13.0, 4.3, ["these two bring", "three quarters"], pos="left", colour="mutedtext")
    c.arrow((12.2, 4.75), (12.2, 5.28), color=GREY, width=1.0)
    says(c, 13.1, 0.45, "computed from the invented pulse of Chapter 7")
