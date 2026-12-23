"""P4, Chapter 13, fig:jum-check-delay. Three bands after a flash, without their names."""

from _p4_13 import BACK, FORWARD, USED, WIDE, frame, math, page

from chb.figlib import figure


@figure("p4-13-check-delay", size=(WIDE, 2.55), kind="graph",
        alt="Three curves of the heights of three bands, from just before the flash to 20 microseconds. Band 1 is at zero before the flash, high after it, and falls to zero. Band 2 is at 100 before the flash, drops to 60 and stays. "
            "Band 3 starts at zero and rises to a level of 45.")
def three(c):
    page(c, WIDE, 2.55)
    f = frame(c, (-4, 20), (0, 100), (1.2, 1.05, 8.9, 5.4))
    f.axes("t", "\\mathrm{height}", "µs", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 50, 100), over=0.3)
    f.curve((( -4, 0, 0), (0, 0, 78)), color=BACK, width=2.0)
    f.curve(lambda t: 78 * math.exp(-t / 5), 0, 20, color=BACK, width=2.0)
    f.curve(((-4, 0, 0, 20), (100, 100, 60, 60)), color=USED, width=2.0)
    f.curve(lambda t: 45 * (1 - math.exp(-t / 5)), 0, 20, color=FORWARD, width=2.0)
    c.text(f(13, 67), "band 2", pos="center", color=USED)
    c.text(f(17.4, 33), "band 3", pos="center", color=FORWARD)
    c.text(f(15.5, 11), "band 1", pos="center", color=BACK)
    c.path([tuple(f(0, 0)), tuple(f(0, 100))], color="muted", width=0.9, dash="dashed")
    c.text(f(0.4, 92), "flash", pos="right", gap=0, color="muted")
