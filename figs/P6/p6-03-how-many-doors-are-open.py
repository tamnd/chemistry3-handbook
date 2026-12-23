"""P6, Chapter 3, fig:prt-doors. A house with two doors at three temperatures."""

from _p6_03 import BACK, FACTOR, FULL, TABLE, door, page, rect, words

from chb.figlib import figure


@figure("p6-03-how-many-doors-are-open", size=(FULL, 3.0), kind="drawing",
        alt="The same house three times, at 50, 100 and 300 K. The lower door is fully open each time. The upper "
            "door is open by 9, 30 and 67 percent. Under the houses stand the numbers of open doors 1.09, 1.30 and "
            "1.67.")
def f(c):
    page(c, FULL, 3.0)
    for i, (t, percent) in enumerate(((50, 9), (100, 30), (300, 67))):
        x, q = 0.85 + 4.25 * i, TABLE[t][0]
        assert round(100 * (q - 1)) == percent
        rect(c, x, 1.35, x + 2.9, 5.6, width=1.1, fill="#6B7280", k=0.94, layer=BACK)
        c.path([(x - 0.25, 5.6), (x + 1.45, 6.75), (x + 3.15, 5.6)], width=1.1)
        words(c, x + 1.45, 6.05, f"{t} K")
        door(c, x + 0.45, 1.35, 1)
        door(c, x + 0.45, 3.65, q - 1)
        c.segment((x, 3.45), (x + 2.9, 3.45), width=0.8)
        words(c, x + 1.45, 2.1, "100 \\%", pos="right", color=FACTOR)
        words(c, x + 1.45, 4.4, f"{percent} \\%", pos="right", color=FACTOR)
        words(c, x + 1.45, 0.65, f"{q:.2f} doors open")
