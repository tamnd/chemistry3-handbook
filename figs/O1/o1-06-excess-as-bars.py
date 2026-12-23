"""O1, Chapter 6, fig:mir-bars. 90 of one hand and 10 of the other as bars: ten and ten cancel, and eighty are left over."""

from _o1_06 import ONE, OTHER, grey, page, tint, words

from chb.figlib import FULL, figure

A, B = 90, 10
K = 0.118                                                 # cm for one molecule in a hundred


def bar(c, x, y, n, col, text, pale=False):
    c.path([(x, y - 0.33), (x + K * n, y - 0.33), (x + K * n, y + 0.33), (x, y + 0.33)], closed=True, fill=tint(col, 0.85 if pale else 0.3),
           color=col, width=1.0)
    for k in range(10, n, 10):
        c.segment((x + K * k, y - 0.33), (x + K * k, y - 0.2), color=col, width=0.7)
    words(c, x + K * n / 2, y, text, "ink")


@figure("o1-06-excess-as-bars", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Upper row: a long bar for 90 molecules that turn light to the right and a short bar for 10 that turn it to the left. Lower row: the long "
            "bar is cut into 80 that are left over and 10 that pair with the other 10.")
def bars(c):
    page(c, FULL, 1.95)
    x0 = 0.65
    bar(c, x0, 4.1, A, ONE, "90 turn to the right")
    bar(c, x0 + K * A + 0.3, 4.1, B, OTHER, "10")
    words(c, x0 + K * A + 0.9, 4.72, "to the left", OTHER)
    over = A - B
    assert over == 80 and (100 + over) / 2 == A
    bar(c, x0, 1.95, over, ONE, "80 are left over")
    x1 = x0 + K * over + 0.35
    bar(c, x1, 1.95, B, ONE, "10", pale=True)
    bar(c, x1 + K * B, 1.95, B, OTHER, "10", pale=True)
    c.path([(x0 + K * over / 2, 3.65), (x0 + K * over / 2, 2.4)], color="muted", width=1.0, arrow="->")
    c.path([(x0 + K * (over + 5), 3.65), (x1 + K * B / 2, 2.4)], color="muted", width=1.0, arrow="->")
    c.path([(x0 + K * (A + 5) + 0.3, 3.65), (x1 + K * 1.5 * B, 2.4)], color="muted", width=1.0, arrow="->")
    words(c, x0 + K * over / 2, 1.2, r"the excess: 80 \%")
    grey(c, x1 + K * B, 1.2, "undo each other")
    grey(c, x0 + K * over / 2, 0.65, "the scale shows 80 of 100 marks")
