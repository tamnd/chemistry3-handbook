"""F2, Chapter 8, fig:dis-stop-in-order. The end of a distillation as a time line, without numbers."""

from _f2_08 import DYE, PUSH, WATER, tint

from chb.figlib import WIDE, figure

ROWS = (("the bath is up", 0.0, 3.0, PUSH), ("vapour comes over", 0.0, 5.0, DYE), ("cooling water runs", 0.0, 7.6, WATER), ("glass comes apart", 8.2, 10.0, "#0F6868"))


@figure("f2-08-stop-in-order", size=(WIDE, 1.9), kind="graph",
        alt="Four bars over one time axis. The bar for the bath ends first. The bar for the vapour ends a while later, and the bar for the cooling water after that. Only then the glass comes apart.")
def stop(c):
    for k, (name, a, b, colour) in enumerate(ROWS):
        y = 3.9 - 1.1 * k
        c.path([(a, y - 0.32), (b, y - 0.32), (b, y + 0.32), (a, y + 0.32)], closed=True, fill=tint(colour, 0.35), color=colour, width=0.7)
        c.text((-0.25, y), name, pos="left")
        if k < 3:
            c.segment((b, y - 0.4), (b, -0.1), color="muted", width=0.6, dash="dashed")
    c.arrow((0, -0.1), (10.6, -0.1), color="ink")
    c.text((10.6, -0.55), "time", pos="left")
