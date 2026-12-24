"""F5, Chapter 10, for a problem: thirty molecules in thirty equal boxes."""

from _f5_10 import CHOSEN, Dice, page

from chb.figlib import WIDE, figure


@figure("f5-10-problem-boxes", size=(WIDE, 1.9), kind="particles",
        alt="Thirty equal boxes in three rows of ten, with thirty dots in them. The numbers of dots are, row by row, 1 4 2 1 1 0 1 0 0 0, then 0 0 2 1 2 0 0 0 2 0, then 1 2 1 2 3 1 0 1 1 1.")
def boxes(c):
    page(c, WIDE, 1.9)
    dice, count = Dice(10), [0] * 30
    for _ in range(30):
        count[int(30 * dice.next())] += 1
    assert count == [1, 4, 2, 1, 1, 0, 1, 0, 0, 0, 0, 0, 2, 1, 2, 0, 0, 0, 2, 0, 1, 2, 1, 2, 3, 1, 0, 1, 1, 1] and count.count(0) == 11
    w, h = 1.05, 1.5
    spots = {0: [], 1: [(0, 0)], 2: [(-0.2, 0.25), (0.22, -0.2)], 3: [(-0.22, 0.3), (0.2, 0.1), (-0.1, -0.35)], 4: [(-0.22, 0.35), (0.22, 0.25), (-0.2, -0.2), (0.2, -0.38)]}
    for k, n in enumerate(count):
        x, y = 0.15 + w * (k % 10), 3.2 - h * (k // 10)
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="ink", width=0.9, fill="white")
        for i, (a, b) in enumerate(spots[n]):
            s = 0.12 * ((k * 7 + i * 3) % 5 - 2) / 2
            c.circle((x + w / 2 + a + s, y + h / 2 + b - s), 0.12, n=24, color=CHOSEN, width=0.7, fill=CHOSEN)
