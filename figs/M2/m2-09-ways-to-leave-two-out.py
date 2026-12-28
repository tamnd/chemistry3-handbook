"""In how many ways can two places stand empty? All six ways for 4 places, and one way each for 9 and 16 places."""

from itertools import combinations

from _m2_vac import *


def grid(c, x, y, n, d, out, r=0.3):
    for k in range(n * n):
        p = (x + d * (k % n), y + d * (k // n))
        if k in out:
            c.circle(p, r * d, fill="white", color=ROSE, width=1.4, dash="dashed")
        else:
            c.circle(p, r * d, fill=tint(POS, 0.5), color=POS, width=0.9)


@figure("m2-09-ways-to-leave-two-out", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Left: six small squares of four places, and in each of them two other places are empty. Middle: nine places, two of them empty, one of 36 ways. Right: sixteen places, two of them empty, one of 120 ways.")
def ways(c):
    page(c, FULL, 1.75)
    for k, out in enumerate(combinations(range(4), 2)):
        grid(c, 0.75 + 1.6 * (k % 3), 2.95 - 1.55 * (k // 3), 2, 0.62, out)
    grid(c, 6.55, 1.55, 3, 0.86, (1, 6))
    grid(c, 10.35, 1.45, 4, 0.68, (4, 14))
    for x, t in ((2.65, "4 places: 6 ways"), (7.41, "9 places: 36 ways"), (11.37, "16 places: 120 ways")):
        words(c, x, 0.55, t)
