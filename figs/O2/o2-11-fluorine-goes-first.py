"""O2, Chapter 11, fig:dzn-fluorine-first. Two ways over two passes, for fluorine and for iodine. The heights are for the eye."""

from _o2 import page
from _o2_11 import CENTRE, IN, OUT, axes, line, say, smooth

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-11-fluorine-goes-first", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two energy curves with two passes and a valley between. The full blue curve for fluorine has a lower first pass than the dashed brown curve for iodine. The second pass is far lower than the first one in both, and both end below the start. "
            "At the first pass the bond C-X is still whole, and at the second pass it opens.")
def first(c):
    page(c, FULL, H)
    axes(c, 0.5, 0.75, 13.2, 6.75)
    fluorine = smooth([(0.9, 1.9), (2.4, 1.9), (5.2, 4.5), (7.4, 3.0), (8.9, 3.6), (11.2, 1.15), (12.9, 1.15)])
    iodine = smooth([(0.9, 1.9), (2.4, 1.9), (5.2, 5.75), (7.4, 3.95), (8.9, 4.3), (11.2, 1.5), (12.9, 1.5)])
    c.curve(iodine, color=OUT, width=1.5, dash="dashed")
    c.curve(fluorine, color=IN, width=1.8)
    say(c, 5.2, 6.05, "iodine", OUT)
    say(c, 5.2, 3.7, "fluorine", IN)
    line(c, (6.35, 4.5), (6.35, 5.75), colour=CENTRE, width=1.2)
    for y in (4.5, 5.75):
        line(c, (6.22, y), (6.48, y), colour=CENTRE, width=1.2)
    say(c, 6.6, 5.6, "the first pass decides:", CENTRE, pos="right")
    say(c, 6.6, 5.15, "the bond to the guest is still whole", CENTRE, pos="right")
    say(c, 9.75, 3.75, "here the guest leaves", pos="right")
    say(c, 1.65, 1.5, "start")
    say(c, 7.4, 2.6, "the ion")
