"""F5, Chapter 10: a cell with thirty copies in three views."""

from _f5_10 import CHOSEN, FINE, LN2, MINUTE, STRUT, Dice, copy, lives, steps

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f5-10-three-views-thirty", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of one cell after ten minutes. What you see: a long cell with a round end on each side, and nothing in it to see. What "
            "the particles do: fourteen of thirty copies are whole, drawn as filled dots, and sixteen are gone, drawn as open rings. What the "
            "symbols say: the smooth curve of the law and beside it the stairs of the count, from 30 down to 1 in an hour.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.rounded_rect(0.8, 3.1, 9.2, 6.5, 1.65, color="ink", width=1.3, fill="#E8EEF5")
    see.rounded_rect(1.15, 3.42, 8.85, 6.18, 1.35, color="muted", width=0.6, fill="#F6F9FC")
    see.text((5, 4.8), STRUT + "one cell", size=FINE)
    see.text((5, 0.75), STRUT + "no copy can be seen", size=FINE)
    do.rounded_rect(0.5, 2.0, 9.5, 7.7, 1.5, color="ink", width=1.0, fill="#F6F9FC")
    end = lives(30, MINUTE, 60, Dice(10))
    left = [e is None or e > 10 for e in end]
    assert sum(left) == 14
    for j, here in enumerate(left):
        copy(do, 1.75 + 1.3 * (j % 6), 2.95 + 0.95 * (j // 6), here, r=0.27)
    do.text((5, 0.75), STRUT + "14 are whole, 16 are gone", size=FINE)
    count = steps(30, 60, MINUTE, Dice(10))

    def at(t, n):
        return 1.5 + 7.6 * t / 60, 2.2 + 5.3 * n / 30

    symbols.path([(1.5, 7.9), (1.5, 2.2), (9.4, 2.2)], color="ink", width=0.8)
    symbols.path([at(t, 30 * 2.718281828**(-LN2 * t / 10)) for t in range(61)], color="muted", width=1.5)
    pts = [at(0, 30)]
    for t in range(1, 61):
        pts += [at(t, count[t - 1]), at(t, count[t])]
    symbols.path(pts, color=CHOSEN, width=1.1)
    symbols.text((1.2, 7.5), "30", size=FINE, pos="left", gap=0)
    symbols.text((1.2, 2.2), "0", size=FINE, pos="left", gap=0)
    symbols.text((6.4, 6.6), STRUT + "curve: the law", size=FINE, color="muted")
    symbols.text((6.4, 5.5), STRUT + "stairs: the count", size=FINE, color=CHOSEN)
    symbols.text((5.4, 0.75), STRUT + "one hour", size=FINE)
