"""S1, Chapter 10, fig:frm-cotton-bush. From the cotton bush to thread and to a shirt."""

from _s1 import CM, Art, ground, page, thing
from _s1_10 import EARTH, arrow, cotton, spool

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-cotton-bush", size=(FULL, 2.7), kind="drawing",
        alt="On the left a low bush with green leaves and white balls of cotton. An arrow goes to a spool with white thread, and a second arrow goes to a "
            "shirt.")
def cotton_bush(c):
    page(c, FULL, 2.7)
    b = (0.05, 0.05, 13.4, CM * 2.7 - 0.05)
    ground(c, *b, floor=1.15, under=EARTH)
    cotton(Art(c, (2.4, 0.75), 1.55))
    arrow(c, (4.9, 3.4), (6.0, 3.4))
    spool(Art(c, (7.1, 1.7), 1.25))
    arrow(c, (8.75, 3.4), (9.85, 3.4))
    thing(Art(c, (11.65, 1.55), 1.3), "shirt", "cloth")
