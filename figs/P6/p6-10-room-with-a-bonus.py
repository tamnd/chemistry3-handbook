"""P6, Chapter 10, fig:vir-bonus. What a place counts near an atom at 150 K, in space and on the ring."""

from _p6_10 import BACK, FACTOR, FULL, GREY, WELL, ball, exp, page, rect, tint, words

from chb.figlib import figure


@figure("p6-10-room-with-a-bonus", size=(FULL, 3.1), kind="drawing",
        alt="Above, a grey disc with a 0 stands for the places in the atom. A coloured ring around it has the number 1.86, "
            "and the white room outside has a 1. Below, a row of ten squares with the numbers 1, 1, 1, 1, 1.86, 0, 1.86, 1, "
            "1, 1. The blue bead sits on the square with the 0. The sum is 10.72.")
def fig(c):
    page(c, FULL, 3.1)
    bonus = exp(WELL[2] / 150)
    assert f"{bonus:.2f}" == "1.86" and f"{2 * bonus + 7:.2f}" == "10.72"
    x, y, d = 4.0, 5.1, 1.3
    c.circle((x, y), 1.7 * d, color=FACTOR, width=1.0, fill=tint(FACTOR, 0.72), layer=BACK)
    c.circle((x, y), d, color=GREY, width=1.0, fill=tint(GREY, 0.78), layer=BACK)
    ball(c, x, y, d / 2)
    words(c, x, y - 0.95, "0")
    words(c, x + 1.36 * d, y, "1.86")
    words(c, x + 2.4 * d, y + 0.0, "1")
    for v, s, color in ((6.3, "in the atom: a place counts nothing", GREY), (5.1, "beside it: a place counts 1.86", FACTOR), (3.9, "farther away: a place counts one", "ink")):
        words(c, 7.7, v, s, pos="right", color=color)
    row, a = [1, 1, 1, 1, bonus, 0, bonus, 1, 1, 1], 1.0
    for i, v in enumerate(row):
        u = 0.6 + a * i
        rect(c, u, 1.2, u + a, 1.2 + a, color="ink", fill=FACTOR if v > 1 else GREY if v == 0 else None, k=0.72, width=0.8)
        words(c, u + a / 2, 0.85, "0" if v == 0 else "1" if v == 1 else "1.86")
    ball(c, 6.1, 1.7, 0.36)
    words(c, 10.9, 1.7, "ten places", pos="right")
    words(c, 10.9, 0.85, "sum: 10.72", pos="right", color=FACTOR)
