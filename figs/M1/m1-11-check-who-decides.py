"""M1, Chapter 11, fig:tac-check-decides. Check question: three invented samples with their shares of mm, mr and rr."""

from _m1_11 import GREY, page, shares, words
from chb.figlib import FULL, figure


@figure("m1-11-check-who-decides", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three bars. A: 73, 18 and 9 percent. B: 81, 18 and 1 percent. C: 25, 50 and 25 percent.")
def check_who_decides(c):
    page(c, FULL, 2.5)
    for y, name, three in ((4.45, "A", (73, 18, 9)), (2.75, "B", (81, 18, 1)), (1.05, "C", (25, 50, 25))):
        words(c, 0.4, y + 0.3, name)
        shares(c, 1.0, y, 9.0, 0.65, three, names=False)
        words(c, 10.4, y + 0.32, ",  ".join(f"{v}" for v in three) + "\\%", pos="right")
    for x, name in ((2.0, "$mm$"), (7.9, "$mr$"), (9.55, "$rr$")):
        words(c, x, 5.6, name)
    words(c, 0.4, 0.35, "invented numbers", pos="right", colour=GREY)
