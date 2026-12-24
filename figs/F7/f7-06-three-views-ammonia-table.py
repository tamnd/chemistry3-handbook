"""F7, Chapter 6, fig:chr-three-views. A closed bottle, a molecule and nine numbers."""

from _f7 import page
from _f7_06 import DARK, HEAD, MIRROR, ROWS, TURN, ammonia3, move, numbers, row, square, tint

from chb.figlib import FULL, figure


@figure("f7-06-three-views-ammonia-table", size=(FULL, 2.5), kind="three-views",
        alt="Three views of ammonia. What you see: a closed brown bottle with the label ammonia. What the particles do: a molecule with nitrogen at the top and three hydrogen atoms below. What the symbols say: the character table of C3v with nine numbers.")
def views(c):
    page(c, FULL, 2.5)
    for x, words in ((2.0, "what you see"), (6.4, "what the particles do"), (10.95, "what the symbols say")):
        c.text((x, 5.95), words)
    glass = tint("#92400E", 0.45)
    c.path([(1.0, 0.6), (3.0, 0.6), (3.0, 3.3), (2.4, 4.0), (2.4, 4.45), (1.6, 4.45), (1.6, 4.0), (1.0, 3.3)], closed=True, color=DARK, fill=glass, width=1.3)
    square(c, (1.5, 4.45), (2.5, 5.05), color=DARK, fill="#475569", width=1.1)
    square(c, (1.05, 1.3), (2.95, 2.7), color=DARK, fill="white", width=0.8)
    c.text((2.0, 2.25), "ammonia", size="small")
    c.label((2.0, 1.72), r"\mathrm{NH_3}", pos="center", size="small")
    ammonia3(c, (28, 20, 1.35, (6.4, 3.0)))
    at = numbers(c, 10.0, 4.3, list(ROWS["C3v"].values()), cell=(1.05, 0.85), side=[row(r) for r in ROWS["C3v"]], heads=[move(n, k) for k, n in HEAD["C3v"]],
                 head_colours=("ink", TURN, MIRROR))
    assert at(0, 0)
