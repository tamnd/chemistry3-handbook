"""S1, Chapter 3, fig:fee-problem-boot-and-sock. A boot and a sock: one word fits both."""

from _s1 import card, page, thing
from _s1_03 import standing_sock

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-problem-boot-and-sock", size=(FULL, 1.45), kind="drawing", alt="Two cards. On one is a green boot of rubber, and on the other a violet sock.")
def boot_and_sock(c):
    page(c, FULL, 1.45)
    for k in range(2):
        x = 2.25 + 4.6 * k
        a = card(c, x, 0.05, x + 4.36, 3.6)
        if k == 0:
            thing(a.sub((-0.2, 0.1)), "boot", "rubber")
        else:
            standing_sock(a.sub((-0.45, 0.25), 1.05), "cloth")
