"""P6, Chapter 3, fig:prt-squeeze. A box at three lengths, the still picture of the moving figure."""

from _p6_03 import FULL, STORE, levels, page, rect, words

from chb.figlib import figure


@figure("p6-03-squeeze-a-box", size=(FULL, 2.9), kind="drawing",
        alt="A box with a wall on the right that moves in, at the lengths 1.0, 0.9 and 0.8. Twelve molecules sit on "
            "the first four levels: five, four, two and one in each box. The levels go up, the numbers stay, and "
            "the temperature goes from 300 to 370 and 469 K.")
def f(c):
    page(c, FULL, 2.9)
    for i, (length, t) in enumerate(((1.0, 300), (0.9, 370), (0.8, 469))):
        k = 1 / length**2
        assert round(300 * k) == t
        x, w = 0.6 + 4.4 * i, 3.3 * length
        rect(c, x - 0.14, 1.5, x, 6.8, color=STORE, fill=STORE, k=0.5, width=0.7)
        rect(c, x + w, 1.5, x + w + 0.14, 6.8, color=STORE, fill=STORE, k=0.2, width=0.7)
        c.segment((x, 1.5), (x + w, 1.5), width=0.9)
        levels(c, x, x + w, 1.5, 0.2 * k, (1, 4, 9, 16), (5, 4, 2, 1), r=0.115)
        words(c, x + w / 2, 1.0, f"length {length:.1f}")
        words(c, x + w / 2, 0.45, f"{t} K")
