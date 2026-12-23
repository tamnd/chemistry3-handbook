"""E1, Chapter 14, fig:day-iodine-stock. 4.5 mL of tincture and 40.5 mL of water, and the limit of 5 mL."""

from _e1 import page
from _e1_14 import CLEAR, GOOD, IODINE, STOP, cup, jar, say, syringe

from chb.figlib import FILL, WIDE, figure, tint

COLOURS = "real"


@figure("e1-14-stock-of-iodine", size=(WIDE, 2.35), kind="drawing",
        alt="A syringe with 4.5 mL of tincture plus a cup with 40.5 mL of water gives a jar with 45 mL of iodine stock. Below, a bar of 4.5 mL stands under a mark at 5 mL, the limit for one home lab.")
def stock(c):
    page(c, WIDE, 2.35)
    assert abs(45 * 0.1 - 4.5) < 1e-9
    syringe(c, 1.4, 2.95, 1.5, 0.22, 0.75, IODINE, "I")
    say(c, 3.05, 3.7, "+")
    cup(c, 4.7, 2.95, 1.7, 1.7, 0.6, CLEAR)
    c.arrow((6.2, 3.7), (7.2, 3.7), width=1.4)
    jar(c, 8.7, 2.95, 1.6, 1.7, 0.66, tint(IODINE, 0.25))
    for x, a in ((1.4, "4.5 mL tincture"), (4.7, "40.5 mL water"), (8.7, "45 mL stock")):
        say(c, x, 2.5, a)
    x0, per = 2.1, 1.35
    c.path([(x0, 0.75), (x0 + 4.5 * per, 0.75), (x0 + 4.5 * per, 1.25), (x0, 1.25)], closed=True, color="ink", width=0.8, fill=IODINE, layer=FILL)
    c.segment((x0 + 5 * per, 0.6), (x0 + 5 * per, 1.45), color=STOP, width=2.0)
    say(c, x0 - 0.2, 1.0, "tincture", pos="left")
    for v, words, colour in ((0, "0", "muted"), (4.5, "4.5 mL", GOOD)):
        say(c, x0 + v * per - (0.3 if v else 0), 0.3, words, colour)
    say(c, x0 + 5 * per + 0.2, 1.0, "limit 5 mL", STOP, pos="right")
