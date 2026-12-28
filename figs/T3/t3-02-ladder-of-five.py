"""T3, Chapter 2, fig:hzx-ladder-of-five. Five steps with a width that shrinks from the first to the last."""

from _t3 import GREY, MASS, page, words
from _t3_02 import rect
from chb.figlib import FULL, figure


@figure("t3-02-ladder-of-five", size=(FULL, 3.3), kind="drawing",
        alt="Five bars under each other, all with the same middle. The first is the widest and the last the narrowest. 1 leave it "
            "out, a part that needs no degreasing. 2 another or less, soapy water, a wipe. 3 close it in, a lid, a hood. 4 make a "
            "rule, two hours a day. 5 wear something, a mask, gloves.")
def views(c):
    page(c, FULL, 3.3)
    S = [("1  leave it out", "a part that needs no degreasing", 6.3), ("2  another, or less", "soapy water, a wipe", 5.4), ("3  close it in", "a lid, a hood", 4.6), ("4  make a rule", "two hours a day", 3.8), ("5  wear something", "a mask, gloves", 3.3)]
    for i, (a, b, w) in enumerate(S):
        y = 7.3 - 1.45 * i
        rect(c, 3.5 - w / 2, y - 0.5, 3.5 + w / 2, y + 0.5, MASS, MASS, 0.55 + 0.09 * i, 1.1)
        words(c, 3.5, y, a)
        words(c, 7.3, y, b, pos="right")
        if i < 4:
            c.arrow((3.5, y - 0.55), (3.5, y - 0.92), color=GREY, width=1.0)
    c.arrow((13.0, 7.7), (13.0, 1.1), color=GREY, width=1.0)
    words(c, 12.8, 0.6, "carries fewer people, for less time", pos="left", colour=GREY)
