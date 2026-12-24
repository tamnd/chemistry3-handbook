"""P6, Chapter 2, fig:bol-check-next-bar. Three bars of a falling row; the fourth place is empty."""

from _p6_02 import FULL, GREY, SMALL, bars, page, words

from chb.figlib import figure


@figure("p6-02-check-next-bar", size=(FULL, 2.3), kind="graph",
        alt="Bars of 400, 240 and 144 players with 0, 1 and 2 squares. The place for 3 squares has a dashed frame "
            "with a question mark.")
def f(c):
    page(c, FULL, 2.3)
    values = [400, 240, 144]
    assert abs(values[1] / values[0] - 0.6) < 1e-9 and values[2] / values[1] == 0.6
    bars(c, 3.4, 1.4, values, 0.0088, width=1.1, gap=0.5, names="012", tops=[str(v) for v in values])
    x = 3.4 + 3 * 1.6
    c.path([(x, 1.4), (x + 1.1, 1.4), (x + 1.1, 4.92), (x, 4.92)], closed=True, dash="dashed", width=0.8, color=GREY)
    words(c, x + 0.55, 3.1, "?")
    words(c, x + 0.55, 1.13, "3", size=SMALL)
    words(c, 6.4, 0.45, "squares in hand")
    words(c, 0.5, 4.9, "players", pos="right")
