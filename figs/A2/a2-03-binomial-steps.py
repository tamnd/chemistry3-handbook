"""A2, Chapter 3, fig:twp-steps. The rows of the binomial coefficients for one to four atoms, and the patterns of bromine beside them."""

from _a2_03 import FULL, GREY, MASS, STRUT, figure, halogens, math, page, small, tint


@figure("a2-03-binomial-steps", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="A triangle of boxes with the rows 1 1, 1 2 1, 1 3 3 1 and 1 4 6 4 1. Thin lines lead from each box to the two "
            "boxes below it. Beside each row stand the bars of bromine: two equal ones, then 51, 100, 49, then 34, 100, 97, "
            "32, then five bars with the third one the tallest.")
def binomial_steps(c):
    page(c, FULL, 3.35)
    top, gap, wide = 7.3, 1.83, 1.62
    at = lambda n, k: (4.35 + wide * (k - n / 2), top - gap * (n - 1))
    for n in range(1, 4):
        for k in range(n + 1):
            for d in (0, 1):
                c.segment((at(n, k)[0], at(n, k)[1] - 0.36), (at(n + 1, k + d)[0], at(n + 1, k + d)[1] + 0.36), color=GREY, width=0.7)
    for n in range(1, 5):
        for k in range(n + 1):
            x, y = at(n, k)
            c.rounded_rect(x - 0.42, y - 0.36, x + 0.42, y + 0.36, 0.08, color="ink", width=0.9, fill=tint(MASS, 0.85))
            c.text((x, y), STRUT + str(math.comb(n, k)), size="large")
        y = at(n, 0)[1]
        small(c, (9.2, 13.2, y - 0.42, y + 0.62), halogens(0, n), room=0.6 + (4 - n), width=5)
        c.text((8.65, y), f"$n = {n}$")
