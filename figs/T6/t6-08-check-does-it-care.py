"""T6, Chapter 8, Section 5, question 1. Four reactions in vessels with one curve."""

from _t6 import A, B, GREY, WRONG, page, panel, says, tint, words
from _t6_08 import FULL, figure

H = 2.5


@figure("t6-08-check-does-it-care", size=(FULL, H), kind="drawing",
        alt="Four cards. One: A turns into B, first order, one temperature. Two: two A meet and turn into B, second order. Three: a radioactive tracer that decays while it flows. Four: A turns into B, first order, and one corner of the vessel is warmer.")
def way(c):
    page(c, FULL, H)
    texts = (("first order,", "one temperature"), ("second order,", "one temperature"), ("a radioactive", "tracer decays"), ("first order, one", "corner is warmer"))
    for k in range(4):
        x = 0.1 + 3.34 * k
        panel(c, x, 0.95, x + 3.2, 6.1, str(k + 1))
        m, y = x + 1.6, 3.85
        words(c, m, 1.85, texts[k])
        if k == 1:
            for d in (-0.18, 0.18):
                c.circle((m - 0.85 + d, y + d * 0.5), 0.2, fill=A, color=A, width=0.6)
        else:
            c.circle((m - 0.85, y), 0.2, fill=A, color=A, width=0.6)
        c.arrow((m - 0.4, y), (m + 0.45, y), width=1.4)
        if k == 2:
            c.circle((m + 0.85, y), 0.2, fill=tint(GREY, 0.8), color=GREY, width=1.2)
            for dx, dy in ((0.35, 0.35), (0.45, 0.0), (0.35, -0.35)):
                c.segment((m + 0.85 + 0.6 * dx, y + 0.6 * dy), (m + 0.85 + 1.3 * dx, y + 1.3 * dy), color=GREY, width=1.1)
        else:
            c.circle((m + 0.85, y), 0.2, fill=tint(B, 0.75), color=B, width=1.6)
        if k == 3:
            c.path([(x + 2.35, 5.0), (x + 3.0, 5.0), (x + 3.0, 4.35)], closed=True, color=WRONG, width=1.2, fill=tint(WRONG, 0.6))
            words(c, x + 2.2, 4.95, "warm", pos="left", colour=WRONG)
    says(c, 13.3, 0.35, "drawn, the curve is the same in all four vessels")
