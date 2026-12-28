"""B3, Chapter 14, chk:cpr-frame. An invented text and four texts after the joining: A has one letter less, B three less, C one more, D is unchanged."""

from _b3 import DNA, GREY, page, tint
from _b3_01 import words
from _b3_14 import row
from chb.figlib import FULL, figure

TEXT = "CATGGTTCACTGAAGCGTACCTTG"
ROWS = (("first", TEXT), ("A", TEXT[:11] + TEXT[12:]), ("B", TEXT[:10] + TEXT[13:]), ("C", TEXT[:12] + "C" + TEXT[12:]), ("D", TEXT))


@figure("b3-14-check-frame", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five rows of letters that begin at the same left edge. First: CATGGTTCACTGAAGCGTACCTTG. A: CATGGTTCACTAAGCGTACCTTG. B: CATGGTTCACAGCGTACCTTG. C: CATGGTTCACTGCAAGCGTACCTTG. D: CATGGTTCACTGAAGCGTACCTTG.")
def check_frame(c):
    page(c, FULL, 1.75)
    for j, (name, text) in enumerate(ROWS):
        y = 3.95 - 0.78 * j - (0.2 if j else 0)
        words(c, 1.5, y, name, "left", "ink" if j else GREY)
        row(c, 1.75, y, text, 0.43, 0.5, fills=dict.fromkeys(range(30), tint(DNA, 0.9 if j else 0.8)))
        for w in range(1, 8):
            if j == 0:
                u = 1.75 + 3 * w * 0.43
                c.segment((u, y - 0.25), (u, y + 0.25), color="ink", width=1.8)
