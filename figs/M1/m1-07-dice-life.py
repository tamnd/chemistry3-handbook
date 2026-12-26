"""M1, Chapter 7: dice life."""

from _m1_07 import ONE, RADICAL, page, throws, tint, words

from chb.figlib import FULL, figure


H = 2.0


@figure("m1-07-dice-life", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five rows of squares with digits from 1 to 6. The rows have 9, 10, 3, 8 and 4 squares, and the last square of each row is a 6 on a red ground.")
def dice_life(c):
    page(c, FULL, H)
    d, lives = throws()
    assert lives[:5] == [9, 10, 3, 8, 4]
    s, i = 0.76, 0
    for k, n in enumerate(lives[:5]):
        y = 4.5 - 0.92 * k
        words(c, 0.3, y, f"life {k + 1}", pos="right")
        for j in range(n):
            x, last = 1.9 + s * j, d[i] == 6
            c.rounded_rect(x, y - 0.31, x + 0.62, y + 0.31, 0.08, fill=tint(RADICAL if last else ONE, 0.75 if last else 0.9), color=RADICAL if last else ONE, width=1.0)
            words(c, x + 0.31, y, str(d[i]))
            i += 1
        words(c, 13.3, y, f"length {n}", pos="left")
