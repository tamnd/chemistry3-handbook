"""T6, Chapter 7. The wrong idea: what is true for the mean is true for each drop."""

from _t6 import GREY, WRONG, cross, page, panel, says, words
from _t6_07 import DYE, FULL, clock, figure, leaves, same

H = 2.75
TIMES = (0.42, 1.2, 2.1, 3.6, 5.9, 10.8)
same(sum(TIMES) / 6, 4.0, 1)
for _k, _t in enumerate(TIMES):
    assert abs(4 * leaves(1, (_k + 0.5) / 6) - _t) < 1.0 + 0.2 * (_k == 5), (_k, 4 * leaves(1, (_k + 0.5) / 6))


@figure("t6-07-error-mean-for-all", size=(FULL, H), kind="drawing",
        alt="Two panels. The first, crossed out: six drops with six clocks that all show four hours. The second: six drops with six clocks that show 25 minutes, 1.2, 2.1, 3.6, 5.9 and 10.8 hours. Their mean is four hours.")
def way(c):
    page(c, FULL, H)
    for k, title in enumerate(("each drop stays 4 hours", "the mean is 4 hours")):
        x = 0.1 + 6.7 * k
        panel(c, x, 0.75, x + 6.5, 6.8, title)
        for i in range(6):
            t = 4.0 if k == 0 else TIMES[i]
            px, py = x + 1.2 + 2.05 * (i % 3), 4.95 - 2.3 * (i // 3)
            clock(c, px, py, r=0.6, turn=t / 12, colour=GREY if k == 0 else DYE)
            words(c, px, py - 0.92, "4 h" if k == 0 else ("25 min" if i == 0 else f"{t} h"))
        if k == 0:
            cross(c, x + 6.1, 6.45, r=0.17, colour=WRONG)
    says(c, 13.3, 0.35, "invented, a stirred tank gives times of this kind")
