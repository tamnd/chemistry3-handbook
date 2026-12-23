"""E1, Chapter 6, fig:pan-years. Two pans of cast iron: one new and pale, one black after long use."""

from _e1 import page

from chb.figlib import FULL, figure, photo


@figure("e1-06-iron-pan-through-the-years", size=(0.95 * FULL, 2.95), kind="photograph",
        alt="Two pans of cast iron side by side, from above. The left one is new, its metal is pale, and its floor shows the fine rings of a tool. The right one is black all over "
            "and has a soft shine.")
def years(c):
    page(c, 0.95 * FULL, 2.95)
    photo.show(c, photo.read("photos/iron-skillets"), 10.4, (1.2, 7.4), credit=False)
    c.text((3.7, 0.72), "new", pos="center")
    c.text((9.0, 0.72), "after long use", pos="center")
    c.text((6.4, 0.22), "Photograph: FiveRings at English Wikipedia, public domain, made smaller", pos="center")
