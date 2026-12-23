"""A1, Chapter 11, fig:cal-lab-luck. The chance to have so many right answers or more by luck, for three glasses."""

from math import comb

from _a1_11 import GREY, RIGHT, STRUT, page, tint

from chb.figlib import FULL, figure

ROUNDS = (6, 10, 12, 18)
LUCK = lambda n, k: sum(comb(n, j) * 2 ** (n - j) for j in range(k, n + 1)) / 3 ** n
assert (round(LUCK(6, 5), 4), round(LUCK(10, 7), 4), round(LUCK(12, 8), 4), round(LUCK(18, 10), 4)) == (0.0178, 0.0197, 0.0188, 0.0433)
assert LUCK(10, 7) == 1161 / 59049


def words(p):
    p *= 100
    return f"{p:.0f}" if p >= 9.5 else f"{p:.1f}" if p >= 0.095 else f"{p:.2f}"


@figure("a1-11-lab-luck-table", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with rows for 6, 10, 12 and 18 rounds and columns for 3 to 12 right answers. Each field holds the chance in percent for this many or more by luck. The first field below 5 percent is green: 5 of 6, 7 of 10, "
            "8 of 12 and 10 of 18.")
def luck(c):
    page(c, FULL, 1.75)
    x, y, w, h = lambda k: 3.3 + 1.02 * (k - 3), lambda r: 2.9 - 0.68 * r, 0.98, 0.62
    c.text((0.0, 3.62), STRUT + "right, or more", pos="right", color="mutedtext")
    for k in range(3, 13):
        c.text((x(k), 3.62), str(k))
    for r, n in enumerate(ROUNDS):
        c.text((0.0, y(r)), STRUT + f"{n} rounds", pos="right")
        first = next(k for k in range(n + 1) if LUCK(n, k) < 0.05)
        for k in range(3, 13):
            if k > n:
                continue
            fill = RIGHT if k == first else tint(RIGHT, 0.85) if k > first else tint(GREY, 0.88)
            c.polygon([(x(k) - w / 2, y(r) - h / 2), (x(k) + w / 2, y(r) - h / 2), (x(k) + w / 2, y(r) + h / 2), (x(k) - w / 2, y(r) + h / 2)], fill=fill, color=None)
            c.text((x(k), y(r)), words(LUCK(n, k)), color="white" if k == first else "ink")
    c.text((x(7.5), 0.25), STRUT + r"chance by luck, in \%", color="mutedtext")
