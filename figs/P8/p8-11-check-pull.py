"""P8, Chapter 11, fig:dlv-check-pull. Four pairs of balls with their radius and gap"""

from _p8_11 import A, GRAIN, RED, page, tint, words

from chb.figlib import figure



def r_nm(k):
    return (100, 200, 200, 50)[k]


@figure("p8-11-check-pull", size=(5.3, 2.2), kind="drawing",
     alt="Four pairs of balls. A has a radius of 100 nanometres and a gap of 2. B has 200 and 4. C has 200 and 1. D has 50 and 5.")
def check_pull(c):
    page(c, 5.3, 2.2)
    for k, (n, r, h, g) in enumerate((("A", 0.42, "100", 2), ("B", 0.84, "200", 4), ("C", 0.84, "200", 1), ("D", 0.21, "50", 5))):
        x, d = (1.25, 4.6, 8.65, 12.1)[k], 0.09 * g
        s = min(r, 0.76)
        for q in (-1, 1):
            c.circle((x + q * (s + d / 2), 3.1), s, fill=tint(GRAIN, 0.6), color=GRAIN, width=1.0)
        words(c, x, 4.9, n)
        words(c, x, 1.75, f"$r$ = {r_nm(k)} nm", size="small")
        words(c, x, 1.2, f"$h$ = {g} nm", size="small", colour=RED)
