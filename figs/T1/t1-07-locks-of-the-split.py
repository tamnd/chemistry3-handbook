"""T1, Chapter 7, Section 4. Five unknown numbers and five equations: three from balances and sums, two from a table."""

from _t1 import page, words
from _t1_03 import key, lock
from _t1_07 import GREY, LIQ, VAP
from _t1_08 import panel

from chb.figlib import FULL, figure

H = 2.6
LOCKS = (r"$x_\mathrm{A}$", r"$x_\mathrm{B}$", r"$y_\mathrm{A}$", r"$y_\mathrm{B}$", r"$\beta$")
assert len(LOCKS) == 3 + 2


@figure("t1-07-locks-of-the-split", size=(FULL, H), kind="drawing",
        alt="A row of five locks with the unknown numbers: the shares of A and B in the liquid, the shares of A and B in the vapour, and the share of the feed that is vapour. Below them two boxes with keys. The left box, balances and sums, has three keys. The right box, a table of measurements, has two keys, the ratios K of A and of B.")
def way(c):
    page(c, FULL, H)
    for k, t in enumerate(LOCKS):
        x = 1.75 + 2.5 * k
        lock(c, x, 4.95, 0.62, colour=GREY)
        words(c, x, 4.05, t)
    panel(c, 0.3, 0.3, 7.5, 3.45, colour=GREY)
    panel(c, 7.8, 0.3, 13.15, 3.45, colour=VAP, share=0.92)
    words(c, 3.9, 3.0, "from balances and sums")
    words(c, 10.47, 3.0, "from a table of measurements")
    for k, t in enumerate((["balance", "of A"], ["balance", "of B"], ["the shares", "make 1"])):
        key(c, 1.1 + 2.3 * k, 2.1, 0.5, colour=LIQ)
        words(c, 1.5 + 2.3 * k, 1.15, t)
    for k, t in enumerate((r"$K_\mathrm{A}$", r"$K_\mathrm{B}$")):
        key(c, 9.0 + 2.3 * k, 2.1, 0.5, colour=VAP)
        words(c, 9.4 + 2.3 * k, 1.2, t)
