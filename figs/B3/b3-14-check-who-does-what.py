"""B3, Chapter 14, fig:cpr-check-who. Five tasks on cards; each has an empty field for P or R."""

from _b3 import GREY, page
from _b3_01 import lines, panel, words
from _b3_14 import blocks, cut, field, ladder
from _b3_strand import base
from chb.figlib import FULL, figure

TASKS = (["feel the two", "letters GG"], ["carry a text", "from the list"], ["pair with", "twenty letters"], ["cut one", "strand"], ["cut the", "other strand"])


@figure("b3-14-check-who-does-what", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five cards. A: feel the two letters GG. B: carry a text from the list. C: pair with twenty letters. D: cut one strand. E: cut the other strand. Under each card is an empty field.")
def who(c):
    page(c, FULL, 1.75)
    for k, task in enumerate(TASKS):
        x0 = 0.1 + 2.7 * k
        m, y = x0 + 1.27, 3.2
        panel(c, x0, 0.1, x0 + 2.55, 4.35, GREY, 0.97)
        words(c, x0 + 0.3, 4.0, "ABCDE"[k])
        lines(c, m, 2.3, task)
        c.polygon([(m - 0.35, 0.4), (m + 0.35, 0.4), (m + 0.35, 1.1), (m - 0.35, 1.1)], fill="white", color=GREY, width=1.0)
        if k == 1:
            blocks(c, m - 0.95, y, ["#B45309", "#1D4ED8"], 0.3, 0.5, 0.45, ends=0.12)
        elif k == 2:
            for j, (a, b) in enumerate((("G", "C"), ("A", "T"), ("C", "G"))):
                base(c, m - 0.6 + 0.6 * j, y - 0.8, a, True)
                base(c, m - 0.6 + 0.6 * j, y + 0.8, b, False)
        else:
            ladder(c, m - 1.0, m + 1.0, y)
            if k == 0:
                field(c, m - 0.3, m + 0.3, y, 0.62, "#FDE7C8", "#B45309")
                words(c, m, y, "GG")
            else:
                cut(c, m, y + (0.25 if k == 3 else -0.25), 0.16)
