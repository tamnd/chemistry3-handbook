"""T6, Chapter 1, wrong ideas. A tank that is rich at its inlet, and the ideal tank beside it."""

from _t6 import cross, hook, page, panel, rect, words
from _t6_01 import FULL, figure
from _vessels import shade, tank

H = 2.75


@figure("t6-01-error-inlet-corner", size=(FULL, H), kind="drawing",
        alt="Two stirred tanks. The left one has a cross: its liquid is dark at the side of the inlet and pale at the side of the outlet. The right one has a hook: its liquid has one pale colour everywhere, the colour of the outlet.")
def way(c):
    page(c, FULL, H)
    for x0, right in ((0.1, False), (6.8, True)):
        panel(c, x0, 0.1, x0 + 6.55, 6.85, "What the ideal tank does" if right else "What many people draw")
        x = x0 + 3.2
        t = tank(c, x, 1.8, w=2.6, h=2.4, reach=1.1, left=1 / 3)
        if not right:
            a, b, d, e = t["box"]
            for i in range(20):
                rect(c, a + 0.05 + (d - a - 0.1) * i / 20, b + 0.14, a + 0.05 + (d - a - 0.1) * (i + 1) / 20 + 0.01, e - 0.03, colour=None, width=0, fill=shade(1 - i / 19 * 2 / 3))
            cross(c, x0 + 5.9, 5.6, r=0.28, width=2.4)
        else:
            hook(c, x0 + 5.9, 5.6, r=0.32, width=2.6)
        words(c, x0 + 3.27, 0.95, ["one mixture everywhere,", "and it is the one of the outlet"] if right else ["rich at the inlet,", "poor at the outlet"])
