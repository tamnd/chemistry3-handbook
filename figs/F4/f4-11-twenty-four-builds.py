"""F4, Chapter 11, fig:han-twenty-four-builds. The chance of each number of R models among 24 models built without a choice."""

from math import comb

from _f4_11 import note, page, tint

from chb.figlib import WIDE, figure

N = 24
P = [comb(N, k) / 2**N for k in range(N + 1)]
assert round(100 * P[12]) == 16 and round(100 * sum(P[10:15])) == 69 and round(100 * sum(P[8:17])) == 94
assert abs(sum(P[k] * (k - 12) ** 2 for k in range(N + 1)) - 6) < 1e-9                          # the standard deviation is 2.45


@figure("f4-11-twenty-four-builds", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Bars for 4 to 20 models of the kind R among 24. The highest bar is at 12 with 16 percent. The bars from 10 to 14 are dark and hold 69 "
            "percent together. At 8 and 16 the bars are at 4 percent, and at 5 and 19 they are hardly to be seen.")
def twenty_four_builds(c):
    page(c, WIDE, 2.2)

    def x(k):
        return 5.55 + 0.53 * (k - 12)

    for pc in (5, 10, 15):
        c.segment((x(3.3), 1.3 + 0.2 * pc), (x(20.7), 1.3 + 0.2 * pc), color="light", width=0.7)
        c.text((x(2.5), 1.3 + 0.2 * pc), rf"{pc}\%")
    for k in range(4, 21):
        h, inside = 20 * P[k], 10 <= k <= 14
        c.path([(x(k) - 0.21, 1.3), (x(k) + 0.21, 1.3), (x(k) + 0.21, 1.3 + h), (x(k) - 0.21, 1.3 + h)], closed=True,
               fill="accent" if inside else tint("accent", 0.65), color="accent", width=0.5)
        if k % 2 == 0:
            c.text((x(k), 1.0), str(k))
    c.segment((x(3.3), 1.3), (x(20.7), 1.3), width=0.8)
    note(c, (x(12), 0.42), r"models with the letter \emph{R}, of 24")
    note(c, (x(16.6), 3.9), r"dark: 69\% of all readers", "accent")
