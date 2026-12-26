"""F7, Chapter 6, fig:chr-marks. What the chapter proves, what it checks and what it states."""

from _f7 import RIGHT, page
from _f7_06 import DARK, MIRROR, hook, square, tint

from chb.figlib import FULL, figure

CARDS = (("proved", RIGHT, (("The mean over all moves", "is left as it is", "by each move."), ("What does not stay", "has the mean zero."), ("Each row but the first", "adds up to zero."))),
         ("checked", MIRROR, (("The rows of ammonia", "stand at right angles."), ("Each is $\\sqrt6$ long."), ("So are the lists", "of the 36 places."))),
         ("stated", "#475569", (("There are as many rows", "as classes."), ("The squares of the first", "column add up to $h$."))))


@figure("f7-06-proved-or-checked", size=(FULL, 3.1), kind="drawing",
        alt="Three cards. Proved, for each group: the mean over all moves is left as it is by each move, what does not stay has the mean zero, and each row but the first adds up to zero. Checked, for ammonia: the rows stand at right angles, each has the length root of six, and the lists of the 36 places stand at right angles too. Stated, and tested by a program for fifteen tables: there are as many rows as classes, and the squares of the first column add up to h.")
def cards(c):
    page(c, FULL, 3.1)
    for k, (head, color, items) in enumerate(CARDS):
        x = 0.25 + 4.4 * k
        square(c, (x, 0.95), (x + 4.15, 7.6), color=color, fill="white", width=1.4)
        square(c, (x, 6.75), (x + 4.15, 7.6), color=color, fill=tint(color, 0.8), width=1.4)
        c.text((x + 2.07, 7.17), head)
        y = 6.25
        for lines in items:
            lines = (lines,) if isinstance(lines, str) else lines
            for w in lines:
                c.text((x + 2.07, y), w, size="small")
                y -= 0.5
            y -= 0.38
        c.text((x + 2.07, 0.45), ("for each group", "for ammonia, by hand", "tested for 15 tables")[k], size="small", color=color)
    assert DARK and hook
