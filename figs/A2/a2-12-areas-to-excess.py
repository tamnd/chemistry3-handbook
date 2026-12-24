"""A2, Chapter 12, fig:hnd-areas. Two lines of one group for four shares. The moving twin is interactive/areas-to-excess."""

from _a2_12 import FULL, GREY, excess, figure, page, two_lines, words

SHARES = (95, 90, 75, 50)


@figure("a2-12-areas-to-excess", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Four small sheets with two lines each. The areas are 95 and 5, 90 and 10, 75 and 25, 50 and 50. Below them stands the excess: 90, 80, 50 and 0 percent.")
def areas(c):
    page(c, FULL, 2.3)
    w = 13.46 / 4
    for k, s in enumerate(SHARES):
        x0 = k * w + 0.05
        c.rounded_rect(x0, 0.95, x0 + w - 0.1, 5.75, 0.12, color=GREY, width=0.8, fill="white")
        two_lines(c, x0 + 0.2, x0 + w - 0.3, 1.25, 3.7, s, 100 - s, name=lambda a: f"{a:.0f}", most=100.0, reach=30.0)
        words(c, x0 + w / 2 - 0.05, 0.45, rf"excess {100 * excess(s, 100 - s):.0f} \%")
