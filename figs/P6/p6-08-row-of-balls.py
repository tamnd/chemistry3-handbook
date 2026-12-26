"""P6, Chapter 8, fig:qui-row. The still picture of the moving figure: four tones of a row of ten balls."""

from _p6_08 import FULL, GREY, MANY, SMALL, WAY, page, row, tone, words

from chb.figlib import figure


@figure("p6-08-row-of-balls", size=(FULL, 3.2), kind="drawing",
        alt="Four rows of ten balls between two walls. The balls of the first lie on one arch, those of the second on two, those of the third"
        " on three. In the last one neighbours lie on opposite sides. The frequencies are 1, 1.98, 2.92 and 6.96.")
def f(c):
    page(c, FULL, 3.2)
    words(c, 11.9, 7.75, "frequency", size=SMALL, color=GREY)
    for i, n in enumerate((1, 2, 3, 10)):
        y = 6.7 - 1.85 * i
        row(c, 1.9, 10.7, y, n, 0.55, r=0.14, color=MANY if n == 10 else WAY)
        words(c, 0.9, y, f"tone {n}", color=MANY if n == 10 else WAY)
        words(c, 11.9, y, f"{tone(n):.2f}")
    assert [f"{tone(n):.2f}" for n in (1, 2, 3, 10)] == ["1.00", "1.98", "2.92", "6.96"]
