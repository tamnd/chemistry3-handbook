"""M1, Chapter 11, fig:tac-check-who. Check question: five statements and four names."""

from _m1_11 import GREY, ONE, box, page, words
from chb.figlib import FULL, figure


@figure("m1-11-check-who-did-what", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Five boxes with statements numbered 1 to 5, and below them four names with the letters A to D.")
def check_who_did_what(c):
    page(c, FULL, 2.6)
    for k, rows_ in enumerate((("chains of ethylene", "near 1 atmosphere"), ("the helix of", "three units"), ("solid polypropylene", "in 1951"), ("the words isotactic", "and atactic"), ("a trace of nickel", "stops the chain"))):
        x, y = 2.25 + 4.48 * (k % 3), 5.6 if k < 3 else 3.55
        box(c, x, y, 4.1, 1.45, rows_, colour=ONE)
        words(c, x - 1.8, y + 0.42, str(k + 1), colour=ONE)
    for k, name in enumerate(("Giulio Natta", "Karl Ziegler", "Hogan and Banks", "Rosita Beati")):
        words(c, 0.35 + 3.3 * k, 1.75, "ABCD"[k] + ": " + name, pos="right")
    words(c, 0.35, 0.8, "one name fits two statements", pos="right", colour=GREY)
