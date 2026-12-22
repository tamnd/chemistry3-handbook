"""F3, Chapter 5, fig:bud-two-dice. All 36 cases of two dice, sorted by the sum."""

from _f3_05 import SPREAD

from chb.figlib import WIDE, figure, school

CASES = {s: [(a, s - a) for a in range(1, 7) if 1 <= s - a <= 6] for s in range(2, 13)}
assert sum(map(len, CASES.values())) == 36 and (len(CASES[2]), len(CASES[7]), len(CASES[12])) == (1, 6, 1)
assert f"{sum((s - 7) ** 2 * len(k) for s, k in CASES.items()) / 36:.2f} {sum((k - 3.5) ** 2 for k in range(1, 7)) / 6:.2f}" == "5.83 2.92"


@figure("f3-05-two-dice", size=(WIDE, 2.7), kind="drawing",
        alt="Eleven columns for the sums 2 to 12. In each column lie the pairs of dice that give this sum, from one pair for 2 up to six pairs "
            "for 7 and down to one pair for 12. The heap has the shape of a triangle.")
def two_dice(c):
    dx, dy, a = 2.7, 1.35, 1.05
    for s, pairs in CASES.items():
        x = dx * (s - 2)
        for i, (p, q) in enumerate(pairs):
            school.die(c, p, at=(x - 0.57, dy * i + 0.75), size=a)
            school.die(c, q, at=(x + 0.57, dy * i + 0.75), size=a)
        c.text((x, -0.75), str(s), color=SPREAD if s == 7 else "ink")
    c.segment((-1.4, 0), (dx * 10 + 1.4, 0), width=0.8)
    c.text((dx * 5, -1.9), "sum of the two dice")
