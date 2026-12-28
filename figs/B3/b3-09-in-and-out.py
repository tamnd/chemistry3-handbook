"""B3, Chapter 9, fig:rbs-in-and-out. One test: come, wait, fall off or go on. The rates are invented."""

from _b3 import EDGE, note, page, tint
from _b3_01 import words
from _b3_09 import RIGHTS, WRONGS
from chb.figlib import FULL, figure


@figure("b3-09-in-and-out", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Two rows of three boxes: outside, in place A, and in the chain. In the row for the right partner the arrow back is thin, 10 in a second. In the row for the nearly right one it is thick, 1000 in a second. The arrow onward is 1 in a second in both. One in 11 right ones and one in 1001 nearly right ones go on.")
def in_out(c):
    page(c, FULL, 2.9)
    for y, title, ink, back, width, out in ((4.85, "right", RIGHTS, "10 per s", 1.6, "1 of 11"), (1.65, "nearly right", WRONGS, "1000 per s", 6.5, "1 of 1001")):
        words(c, 0.1, y + 1.5, title, "right", ink)
        for x, w, name in ((0.1, 2.2, "outside"), (4.7, 2.6, "in place A"), (9.5, 3.8, "in the chain:")):
            c.rounded_rect(x, y - 0.85, x + w, y + 0.95, 0.12, fill=tint(ink, 0.9), color=ink, width=1.1)
            words(c, x + w / 2, y + (0.32 if x > 9 else 0.05), name)
        words(c, 11.4, y - 0.3, out)
        c.arrow((2.45, y + 0.5), (4.55, y + 0.5), color=EDGE, width=2.2)
        words(c, 3.5, y + 0.88, "comes")
        c.arrow((4.55, y - 0.35), (2.45, y - 0.35), color=ink, width=width)
        words(c, 3.5, y - 0.85, back, colour=ink)
        c.arrow((7.45, y + 0.05), (9.35, y + 0.05), color=EDGE, width=1.0)
        words(c, 8.4, y + 0.42, "1 per s")
    note(c, 13.3, 7.1)
