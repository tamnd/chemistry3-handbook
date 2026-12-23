"""E1, Chapter 14, fig:day-last-drops. The colour goes at once, goes slowly, and stays."""

from _e1 import page
from _e1_14 import BLUE, IODINE, box, cup, drop, say

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("e1-14-count-the-drops", size=(FULL, 2.3), kind="drawing",
        alt="Three cups. In the first a small blue cloud: the colour is gone at once, and the counting goes on. In the second a larger, paler cloud: the colour goes "
            "slowly, and you wait after each drop. In the third the whole cup is blue: the colour stays for 20 seconds, and this drop is the last one counted.")
def count(c):
    page(c, FULL, 2.3)
    thin = "#EAF3FA"
    for k, (a, b) in enumerate((("gone at once", "go on"), ("goes slowly", "wait after each drop"), ("stays 20 seconds", "stop: this drop counts"))):
        x = 2.25 + 4.48 * k
        box(c, x - 1.8, 1.45, x + 1.8, 1.6, width=0.6, colour="muted")
        cup(c, x, 1.6, 2.7, 2.6, 0.6, tint(BLUE, 0.35) if k == 2 else thin)
        say(c, x, 0.95, a)
        say(c, x, 0.42, b, "muted")
        drop(c, x, 4.75, 0.13, IODINE)
    x = 2.25
    c.circle((x, 2.85), 0.2, color=None, fill=tint(BLUE, 0.2))
    x += 4.48
    for u, v, r in ((0, 2.6, 0.42), (0.45, 2.4, 0.3), (-0.45, 2.45, 0.3), (0.05, 2.15, 0.35)):
        c.circle((x + u, v), r, color=None, fill=tint(BLUE, 0.55))
    for k in (0, 1):
        c.arrow((4.1 + 4.48 * k, 3.0), (4.85 + 4.48 * k, 3.0), width=1.3)
