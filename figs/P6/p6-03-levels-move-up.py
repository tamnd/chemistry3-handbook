"""P6, Chapter 3, fig:prt-levels-move. The levels of a particle between two walls, before and after a push."""

from _p6_03 import ENERGY, FULL, GREY, SMALL, STORE, page, rect, words

from chb.figlib import figure


@figure("p6-03-levels-move-up", size=(FULL, 2.9), kind="drawing",
        alt="Two boxes with four levels each. The levels stand at 1, 4, 9 and 16 units in the long box. In the box "
            "that is a tenth shorter they stand at 1.23, 4.94, 11.1 and 19.8. Dotted lines join the levels of the "
            "same number.")
def f(c):
    page(c, FULL, 2.9)
    y0, unit = 1.3, 0.25
    more = 1 / 0.9**2
    assert round(100 * (more - 1)) == 23
    for x, length, k, s in ((2.0, 3.6, 1.0, "length 1.0"), (7.8, 3.24, more, "length 0.9")):
        for w in (x - 0.16, x + length):
            rect(c, w, y0, w + 0.16, y0 + 20.6 * unit, color=STORE, fill=STORE, k=0.5, width=0.7)
        c.segment((x, y0), (x + length, y0), width=0.9)
        for n in range(1, 5):
            y = y0 + k * n * n * unit
            c.segment((x, y), (x + length, y), color=ENERGY, width=1.2)
            v = k * n * n
            words(c, x + length + 0.3, y, f"{v:.2f}" if 1 < v < 9 and k > 1 else f"{v:.1f}" if k > 1 else f"{v:.0f}", pos="right", size=SMALL)
        words(c, x + length / 2, 0.65, s)
    for n in range(1, 5):
        c.segment((6.45, y0 + n * n * unit), (7.55, y0 + more * n * n * unit), color=GREY, width=0.8, dash="dotted")
    words(c, 0.4, 6.95, "energy, with the first level of the long box as the unit", pos="right", size=SMALL)
