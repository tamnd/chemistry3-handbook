"""B3, Chapter 14, fig:cpr-frame-after. An invented text of 27 letters before the cut and after three ways to join it."""

from _b3 import EDGE, GREY, RIGHT, WRONG, page, tint
from _b3_01 import words
from _b3_14 import cut, row
from chb.figlib import FULL, figure

TEXT, CUT, PITCH = "ATGGCTAACGTCTTGCAAGACTCAGGC", 13, 0.4
ROWS = (("before", TEXT, "", 0), ("3 letters lost", TEXT[:CUT - 2] + TEXT[CUT + 1:], "in the frame", -3), ("1 letter lost", TEXT[:CUT] + TEXT[CUT + 1:], "out of it", -1), ("1 letter added", TEXT[:CUT] + "T" + TEXT[CUT:], "out of it", 1))


@figure("b3-14-frame-after-the-cut", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four rows of letters in groups of three. The first row is the text before the cut, with the place of the cut marked. In the second three letters are lost: one word less, the other words are as before. In the third one letter is lost and in the fourth one is added: all words behind the cut are red, for they have changed.")
def frame_after(c):
    page(c, FULL, 2.2)
    x = 2.3
    for j, (name, text, end, shift) in enumerate(ROWS):
        y = 4.6 - 1.25 * j
        words(c, x - 0.2, y, name, "left")
        fills = {}
        for k in range(len(text)):
            w = k // 3
            word = text[3 * w:3 * w + 3]
            old = [TEXT[3 * i:3 * i + 3] for i in range(9)]
            same = word in ((old[w:w + 1] if w < len(old) else []) + (old[w + 1:w + 2] if shift == -3 else [])) and (shift in (0, -3) or w < CUT // 3)
            fills[k] = tint(RIGHT if same else WRONG, 0.72 if w % 2 else 0.88)
        row(c, x, y, text, PITCH, 0.5, fills=fills)
        for w in range(len(text) // 3 + 1):
            u = x + 3 * w * PITCH
            if 3 * w <= len(text):
                c.segment((u, y - 0.25), (u, y + 0.25), color=EDGE, width=1.6)
        if end:
            words(c, x + PITCH * len(text) + 0.01, y - 0.55, end, "left", RIGHT if shift == -3 else WRONG)
        if j == 0:
            cut(c, x + CUT * PITCH, y, 0.3)
            words(c, x + CUT * PITCH, y + 0.7, "the cut", colour=WRONG)
        else:
            u = x + (CUT - (2 if shift == -3 else 0)) * PITCH
            words(c, u, y - 0.55, "the seam", colour=GREY)
            c.segment((u, y - 0.38), (u, y - 0.27), color=GREY, width=1.2)
