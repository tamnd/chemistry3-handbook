"""F3, Chapter 4, fig:tru-lab-sign-table. The ten lines of bar 1 with their differences and signs."""

from _f3_04 import BAR, DIFFERENCES, FIRST, LATER, MEAN, READ, SECOND

from chb.figlib import WIDE, figure

assert BAR[:10] == [1] * 10 and BAR[10] != 1
D = DIFFERENCES[:10]
assert D == [9, 5, 5, 1, 6, -2, 0, 4, 3, 0]
X = [0.6, 1.9, 3.6, 5.6, 7.8, 9.4]


@figure("f3-04-lab-sign-table", size=(WIDE, 2.5), kind="drawing",
        alt="A table with the columns bar, spot, first, second, difference and sign, and the ten lines of bar 1. The "
            "differences are 9, 5, 5, 1, 6, minus 2, 0, 4, 3 and 0. Seven signs are plus, one is minus, and two lines "
            "have no sign.")
def lab_sign_table(c):
    for x, words in zip(X, ("bar", "spot", "first", "second", "difference", "sign"), strict=True):
        c.text((x, 0.75), words, pos="center", color="muted" if x < 7 else "ink")
    c.segment((0, 0.4), (10, 0.4), width=0.8)
    c.polygon([(6.7, 0.4), (10, 0.4), (10, -5.6), (6.7, -5.6)], fill="#F4F1EA", color="#F4F1EA", width=0.1)
    for k, d in enumerate(D):
        y = 0.05 - 0.58 * k
        for x, v, colour in ((X[0], 1, "ink"), (X[1], k + 1, "ink"), (X[2], FIRST[k], READ), (X[3], SECOND[k], LATER)):
            c.text((x, y), str(v), pos="center", color=colour)
        c.label((X[4], y), str(d), pos="center")
        c.label((X[5], y), "+" if d > 0 else "-" if d < 0 else "0", pos="center", color=MEAN if d < 0 else "ink")
    c.segment((0, -5.6), (10, -5.6), width=0.8)
