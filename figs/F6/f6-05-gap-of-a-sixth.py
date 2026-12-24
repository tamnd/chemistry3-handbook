"""F6, Chapter 5, fig:tpo-gap. The share of gas in the red powder in 1789, how far the rounding can move it, and the share from the formula of today."""

from _f6_05 import GREY, MASS, POWDER, QUICK, SOURCE, TODAY, dot, figure, page, say

LOW, HIGH = 100 * 3.0 / 44.75, 100 * 4.0 / 45.25                   # both weights may be off by a quarter of a grain
POINT, FORMULA = 100 * (POWDER - QUICK) / POWDER, 100 * MASS["O"] / (MASS["O"] + MASS["Hg"])
assert [round(p, 1) for p in (LOW, HIGH, POINT, FORMULA)] == [6.7, 8.8, 7.8, 7.4] and LOW < FORMULA < HIGH


@figure("f6-05-gap-of-a-sixth", size=(4.77, 1.75), aspect="auto", kind="graph",
        alt="A line of percent from 6 to 10. A blue point at 7.8, the number of 1789, with a bar from 6.7 to 8.8. A green line at "
            "7.4, the value of the formula today, crosses the bar.")
def gap_of_a_sixth(c):
    page(c, 4.77, 1.75)
    x = lambda p: 0.7 + 10.7 * (p - 6) / 4
    c.path([(x(6), 1.1), (x(10) + 0.25, 1.1)], color=GREY, width=1.1, arrow="->")
    for p in range(6, 11):
        c.segment((x(p), 1.01), (x(p), 1.19), color=GREY, width=1.0)
        say(c, x(p), 0.75, str(p), color=GREY)
    say(c, x(8), 0.28, "gas in 100 parts of red powder", color=GREY)
    y = 2.35
    c.segment((x(LOW), y), (x(HIGH), y), color=SOURCE, width=1.8)
    for p in (LOW, HIGH):
        c.segment((x(p), y - 0.16), (x(p), y + 0.16), color=SOURCE, width=1.8)
    c.segment((x(FORMULA), 1.1), (x(FORMULA), 3.35), color=TODAY, width=1.8)
    say(c, x(FORMULA) - 0.12, 3.75, "the formula today: 7.4", color=TODAY)
    dot(c, x(POINT), y, r=0.13)
    say(c, x(POINT) + 0.1, y + 0.42, "1789: 7.8", pos="right", color=SOURCE)
    say(c, x(HIGH) + 0.2, y, ["what the rounding", "leaves open"], pos="right", color=SOURCE)
