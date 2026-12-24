"""F5, Chapter 10: twenty moves between two levels, with the moves that were refused."""

from _f5_10 import CHOSEN, FINE, LOST, LOWER, STRUT, UPPER, Dice, page, says, two_levels

from chb.figlib import FULL, figure


@figure("f5-10-stay-counts-too", size=(FULL, 2.0), kind="graph",
        alt="A line over twenty moves on two levels. It is on the lower level at the start, goes up at move 2, down at 3, up at 4, down at 5, and then stays "
            "down for eight moves that were refused. It goes up again at move 13. Crosses mark each refused move, and the line goes straight on "
            "under them.")
def stay(c):
    page(c, FULL, 2.0)
    record = []
    two_levels(1.0, 20, Dice(10), record=record)
    assert record[:14] == [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]
    ys, w, x0 = (1.55, 3.35), 0.57, 1.5
    for y, words, color in ((ys[1], "up", UPPER), (ys[0], "down", LOWER)):
        says(c, 0.25, y, words, color=color, size="")
        c.segment((x0, y), (13.2, y), color="light", width=0.9)
    pts, now, refused = [(x0, ys[0])], 0, 0
    for i, level in enumerate(record):
        x = x0 + w * i
        if level == now:
            refused += 1
            for s in (-1, 1):
                c.segment((x + w / 2 - 0.09, ys[0] + 0.3 - 0.09 * s), (x + w / 2 + 0.09, ys[0] + 0.3 + 0.09 * s), color=LOST, width=1.3)
        else:
            pts += [(x, ys[now]), (x, ys[level])]
        pts.append((x + w, ys[level]))
        c.text((x + w / 2, 0.85), str(i + 1), size=FINE)
        now = level
    c.path(pts, color=CHOSEN, width=2.0)
    c.text((x0 + 10 * w, 0.35), STRUT + "move", size=FINE)
    says(c, x0, 4.45, f"{refused} crosses: the way up was refused, and the place is counted once more", color=LOST)
