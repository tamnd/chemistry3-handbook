"""P8, Chapter 8: the total of soap in a cup that is half emptied and filled again and again."""

from _p8_08 import CMC, EDGE, FULL, WRONG, figure, page, plot, rect, says, tint, words

TOTAL = [40 / 2 ** k for k in range(4)]
assert TOTAL == [40, 20, 10, 5] and TOTAL[2] > CMC > TOTAL[3]


@figure("p8-08-problem-rinse", size=(FULL, 2.9), kind="graph",
        alt="Four bars for the total of soap in the cup: 40 millimoles per litre at the start, 20 after one round, 10 after two and 5 after "
            "three. A dashed line stands at 8.2, the cmc. Only the last bar is below it.")
def rinse(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.3, 1.15, 12.6, 6.1), (0, 4), (0, 44), (), (0, 10, 20, 30, 40), "", "soap in all, mmol/L", grid=True)
    for k, v in enumerate(TOTAL):
        (x, y0), (_, y1) = at(k + 0.5, 0), at(k + 0.5, v)
        rect(c, x - 0.7, y0, x + 0.7, y1, EDGE, 1.1, tint(EDGE, 0.7))
        words(c, x, y1 + (0.3 if v > CMC else -0.3), f"{v:g}")
        words(c, x, 0.8, ("start", "1 round", "2 rounds", "3 rounds")[k])
    p, q = at(0, CMC), at(4, CMC)
    c.segment(p, q, color=WRONG, width=1.6, dash="dashed")
    words(c, q[0] + 0.1, q[1] + 0.34, "cmc 8.2", pos="left", colour=WRONG)
    says(c, 13.0, 0.25, "computed")
