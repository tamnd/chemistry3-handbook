"""T3, Chapter 2, fig:hzx-job-three-ways. A slip with a coating, a slip with a pigment, a line on a screen."""

from _t3 import GONE, GREY, MASS, page, words
from _t3_02 import lines_of_text, rect
from chb.figlib import FULL, figure


@figure("t3-02-job-three-ways", size=(FULL, 3.1), kind="drawing",
        alt="Three pictures. A paper slip with an ochre coating over all of it, a slip of plain paper with dark lines, and a small "
            "screen with the same lines. Below: the coating is on the fingers of the buyer now and then and of the person at the "
            "till all day; the pigment holds in the paper, and little comes off; from the screen nothing comes off, but it needs a "
            "device and a current.")
def views(c):
    page(c, FULL, 3.1)
    for x, t in ((2.3, "a coating"), (6.73, "a pigment"), (11.2, "a screen")):
        words(c, x, 7.45, t, colour=MASS)
    for x in (4.5, 9.0):
        c.segment((x, 0.4), (x, 7.6), color="light", width=0.8)
    rect(c, 1.5, 3.5, 3.1, 6.9, "ink", GONE, 0.7, 1.1)
    lines_of_text(c, 2.3, 5.2, 1.1, 7, 0.38)
    rect(c, 5.93, 3.5, 7.53, 6.9, "ink", "#FFFFFF", 0.0, 1.1)
    lines_of_text(c, 6.73, 5.2, 1.1, 7, 0.38)
    c.rounded_rect(10.3, 3.5, 12.1, 6.9, 0.2, color="ink", width=2.2, fill="#FFFFFF")
    lines_of_text(c, 11.2, 5.35, 1.2, 6, 0.38)
    c.circle((11.2, 3.75), 0.09, fill=None, color="ink", width=0.9)
    for x, t in ((2.3, ["buyer: a little, seldom", "till: a little, all day"]), (6.73, ["buyer: hardly any", "till: hardly any"]), (11.2, ["buyer: nothing", "till: nothing"])):
        words(c, x, 2.4, t)
    for x, t in ((2.3, ["the same machine"]), (6.73, ["another machine"]), (11.2, ["a device, a current,", "another habit"])):
        words(c, x, 1.0, t, colour=GREY)
