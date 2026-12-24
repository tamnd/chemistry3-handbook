"""P6, Chapter 3, fig:prt-add-the-bars. The factors of the levels 0, 1 and 3, put on top of each other."""

from _p6_03 import FACTOR, FULL, SMALL, arrow, bars, page, pile_of, rect, words

from chb.figlib import figure


@figure("p6-03-add-the-bars", size=(FULL, 2.9), kind="drawing",
        alt="On the left a ladder with the levels 0, 1 and 3. Beside it three bars with the heights 1, 0.794 and "
            "0.5. Then the same bars on top of each other, 2.294 high. On the right the pile drawn with the "
            "height one, with the parts 43.6, 34.6 and 21.8 percent.")
def f(c):
    page(c, FULL, 2.9)
    x = 0.5 ** (1 / 3)
    w = [1, x, x**3]
    q = sum(w)
    assert [round(v, 3) for v in w] == [1, 0.794, 0.5] and round(q, 3) == 2.294
    parts = [round(100 * v / q, 1) for v in w]
    assert parts == [43.6, 34.6, 21.8]
    for e in (0, 1, 3):
        c.segment((0.9, 1.5 + 1.2 * e), (2.4, 1.5 + 1.2 * e), width=1.1)
        words(c, 0.75, 1.5 + 1.2 * e, str(e), pos="left", size=SMALL)
    words(c, 1.65, 0.6, "levels")
    bars(c, 3.5, 1.5, w, 1.95, width=0.6, gap=0.2, color=FACTOR, tops=["1", "0.794", "0.5"], names=["0", "1", "3"])
    words(c, 4.6, 0.6, "factors")
    arrow(c, (6.05, 2.9), (6.75, 2.9))
    y = pile_of(c, 7.2, 1.5, w, 1.95, w=0.8)
    for i, s in enumerate(("0", "1", "3")):
        words(c, 7.6, (y[i] + y[i + 1]) / 2, s, size=SMALL)
    words(c, 7.6, y[-1] + 0.3, "$q$ = 2.294", color=FACTOR)
    words(c, 7.6, 0.6, "pile")
    arrow(c, (8.75, 2.9), (9.45, 2.9))
    y = pile_of(c, 10.0, 1.5, w, 1.95 * 1.2 / q * 1.35, w=0.8)
    for i, p in enumerate(parts):
        words(c, 11.0, (y[i] + y[i + 1]) / 2, f"{p} \\%", pos="right")
    words(c, 10.4, y[-1] + 0.3, "1", color=FACTOR)
    words(c, 10.9, 0.6, "shares")
    rect(c, 10.0, 1.5, 10.8, y[-1], width=1.1)
