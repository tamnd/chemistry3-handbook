"""T4, Chapter 3, Section 1. Who used the 94 million tonnes of hydrogen of 2021."""

from _t4_03 import FULL, GREY, MASS, figure, page, rect, says, tint, words

H = 2.0
USES = (("refineries", 40), ("ammonia", 34), ("methanol", 15), ("iron from ore", 5))


@figure("t4-03-who-uses-hydrogen", size=(FULL, H), kind="graph",
        alt="Bars for the use of 94 million tonnes of hydrogen in 2021: refineries 40, ammonia 34, methanol 15, and iron from ore 5 million tonnes. In percent these are 43, 36, 16 and 5.")
def way(c):
    page(c, FULL, H)
    total = sum(n for _, n in USES)
    assert total == 94 and [round(100 * n / total) for _, n in USES] == [43, 36, 16, 5]
    for k, (name, n) in enumerate(USES):
        y = 4.3 - 0.95 * k
        words(c, 2.9, y, name, pos="left")
        rect(c, 3.0, y - 0.28, 3.0 + 0.18 * n, y + 0.28, colour=MASS, fill=tint(MASS, 0.5))
        words(c, 3.15 + 0.18 * n, y, f"{n} Mt, {100 * n / total:.0f} percent", pos="right")
    c.segment((3.0, 0.95), (3.0, 4.75), color=GREY, width=1.0)
    says(c, 13.2, 0.45, "claimed for 2021 by the source in the text")
