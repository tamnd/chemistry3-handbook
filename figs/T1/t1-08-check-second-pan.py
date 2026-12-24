"""T1, Chapter 8, Section 6. Two open pans in a row. The question, without the answer."""

from _t1 import ENERGY, arrow, page, words
from _t1_08 import MASS, pan

from chb.figlib import FULL, figure

H = 2.5


@figure("t1-08-check-second-pan", size=(FULL, H), kind="apparatus",
        alt="Two pans with juice, both under the pressure of the air. Both are open at the top. Fresh steam heats the jacket of the first pan. A hood catches the steam of the first pan, and it goes through a pipe into the jacket of the second pan. A question mark stands over the second pan.")
def way(c):
    page(c, FULL, H)
    xs = (3.0, 8.2)
    y = 0.95
    pan(c, xs[0], y, 2.6, 2.6, level=0.5, closed=False)
    pan(c, xs[1], y, 2.6, 2.6, level=0.5, closed=False)
    arrow(c, [(1.0, y + 0.2), (xs[0], y + 0.2)], "mass", ENERGY, width=1.6)
    words(c, 1.45, y + 0.8, ["fresh steam", "120 °C"], colour=ENERGY)
    m = xs[0] + 1.3                                              # a hood over the first pan catches its steam
    c.path([(m - 1.35, 3.85), (m - 0.12, 4.4), (m + 0.12, 4.4), (m + 1.35, 3.85)], width=1.3)
    c.path([(m, 4.4), (m, 4.95), (7.2, 4.95), (7.2, y + 0.2), (xs[1], y + 0.2)], color=MASS, width=1.6, arrow="->")
    words(c, 5.75, 5.3, "steam of the first pan")
    words(c, xs[0] + 1.3, 0.5, "at the pressure of the air")
    words(c, xs[1] + 1.3, 0.5, "at the pressure of the air")
    words(c, xs[1] + 1.3, 4.35, "?", size="large")
