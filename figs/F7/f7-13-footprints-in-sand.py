"""F7, Chapter 13, fig:wlp-footprints. Two trails: one of jumps with both feet, one of a walk."""

from _f7_13 import GLIDE, MIRROR, RIGHT, WRONG, foot, page

from chb.figlib import FULL, figure


@figure("f7-13-footprints-in-sand", size=(FULL, 2.35), kind="drawing",
        alt="Two trails of shoe prints that go to the right. In the upper one the left and the right shoe stand side by side. In the lower one they stand in turn. In both the line in the middle is drawn. An arrow in the lower trail shows a push by half a step.")
def f(c):
    page(c, FULL, 2.35)
    for y, walk in ((4.35, False), (1.6, True)):
        c.rounded_rect(0.1, y - 0.98, 13.36, y + 0.98, 0.12, color=None, fill="#F6E7C6")
        c.segment((0.1, y), (13.36, y), color=GLIDE if walk else MIRROR, width=1.4, dash="dotted" if walk else "dashed")
        for k in range(5):
            x = 0.75 + 2.6 * k
            foot(c, (x, y + 0.45), 1)
            foot(c, (x + (1.3 if walk else 0.0), y - 0.45), -1)
    c.arrow((3.35 + 0.6, 1.6), (3.35 + 0.6 + 1.3, 1.6), color=GLIDE, width=2.4)
    c.text((6.7, 3.0), "jumps: the mirror fits", size="small", color=RIGHT)
    c.text((6.7, 0.28), "a walk: the mirror fits only after a push by half a step", size="small", color=GLIDE)
