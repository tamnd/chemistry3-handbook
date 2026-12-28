"""P8, Chapter 9: four molecules with their head areas, for the check."""

from _p8_09 import FOUR, FULL, TAIL, figure, head, math, page, panel, tail, words


@figure("p8-09-check-guess-the-shape", size=(FULL, 2.2), kind="drawing",
        alt="Four molecules, all with twelve carbons in a tail. A has one tail and a head with 0.75 square nanometres. B has one tail and 0.48. C "
            "has two tails and 0.60. D has two tails and 1.00.")
def guess(c):
    page(c, FULL, 2.2)
    for k, (name, (tails, a)) in enumerate(FOUR.items()):
        x = 0.15 + 3.33 * k
        panel(c, x, 0.15, x + 3.17, 5.45, name)
        m = x + 1.58
        w = 1.75 * math.sqrt(a)
        top = 3.75
        for s in ((0,) if tails == 1 else (-0.17, 0.17)):
            tail(c, (m + s, top), 270 + 20 * s, 2.0, 12, 0.07, TAIL, 1.7, bend=20 * s)
        c.path([(m - w / 2, top + 0.6), (m + w / 2, top + 0.6)], arrow="<->", width=1.0)
        head(c, (m, top + 0.17), 0.28)
        words(c, m, top + 0.9, f"{a:.2f} nm²")
        words(c, m, 0.75, ("one tail" if tails == 1 else "two tails"), colour="mutedtext")
