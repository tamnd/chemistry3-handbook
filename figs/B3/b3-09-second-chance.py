"""B3, Chapter 9, fig:rbs-second-chance. Two tests with a payment between them; the still twin of the moving figure. A nearly right partner falls off 100 times as fast as a right one, and half of the right ones fall off in each test."""

from _b3 import EDGE, note, page, tint
from _b3_01 import lines, words
from _b3_09 import RIGHTS, WRONGS, crowd, room
from chb.figlib import FULL, figure


@figure("b3-09-second-chance", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Three rooms in a row. In the first are 10,000 right and 10,000 nearly right partners. After the first test 5000 and 99 are left. Each of them pays one GTP at a gate. After the second test 2500 and 1 are left.")
def second(c):
    page(c, FULL, 3.4)
    xs = (0.25, 4.65, 10.15)
    for x, title, a, b in zip(xs, ("they come", "after test 1", "after test 2"), (10000, 5000, 2500), (10000, 99, 1), strict=True):
        room(c, x, 1.35, 3.05, 6.6, title)
        crowd(c, x + 0.67, 7.15, round(a / 100), RIGHTS)
        words(c, x + 1.52, 5.13, f"{a:,} right".replace(",", "{,}" if False else ","), colour=RIGHTS)
        crowd(c, x + 0.67, 4.55, round(b / 100), WRONGS)
        words(c, x + 1.52, 2.5, f"{b:,} nearly", colour=WRONGS)
        words(c, x + 1.52, 2.08, "right", colour=WRONGS)
    c.arrow((3.4, 5.0), (4.55, 5.0), color=EDGE, width=1.6)
    c.arrow((7.8, 5.0), (10.05, 5.0), color=EDGE, width=1.6)
    c.rounded_rect(8.35, 4.45, 9.45, 5.55, 0.1, fill="#FEF3C7", color="#B45309", width=1.3)
    lines(c, 8.9, 5.21, ["pay", "GTP"], colour="#B45309")
    for x in (4.0, 9.75):
        c.arrow((x, 4.6), (x, 0.95), color=tint(EDGE, 0.3), width=1.2)
    words(c, 4.0, 0.6, "back into the cell")
    words(c, 9.75, 0.6, "back into the cell")
    note(c, 13.3, 8.35, "computed; one dot for 100")
