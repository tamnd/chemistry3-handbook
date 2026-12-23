"""P3, Chapter 5, fig:low-two-numbers. The entropy of steam from heat and from light."""

from _p3_05 import ENTROPY, HEAT, WORK, page, physics, rect, tint, words

from chb.figlib import FULL, figure

LIGHT, REST = 188.8, 3.4


@figure("p3-05-ice-two-numbers", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Two bars for the entropy of steam at 25 degrees, drawn from 180 on. The one from heat ends at 185.4, the one from light at 188.8. The gap between the ends is 3.4 J/(mol K).")
def bars(c):
    page(c, FULL, 1.9)
    f = physics.Frame(c, (180, 191), (0, 1), box=(2.7, 1.2, 12.9, 4.5))
    f.axes("", "", "", "", xticks=(180, 182, 184, 186, 188, 190), yticks=())
    a, b = f(LIGHT - REST, 0)[0], f(LIGHT, 0)[0]
    rect(c, 2.7, 3.25, a, 4.1, tint(HEAT, 0.55), HEAT, 0.9)
    rect(c, 2.7, 1.6, b, 2.45, tint(WORK, 0.6), WORK, 0.9)
    words(c, 2.5, 3.68, "from heat", HEAT, pos="left")
    words(c, 2.5, 2.03, "from light", WORK, pos="left")
    words(c, a - 0.2, 3.68, f"{LIGHT - REST:.1f}", pos="left")
    words(c, b - 0.2, 2.03, f"{LIGHT:.1f}", pos="left")
    c.segment((a, 2.45), (a, 3.25), color="muted", width=0.8, dash="dashed")
    c.segment((b, 2.45), (b, 3.95), color="muted", width=0.8, dash="dashed")
    c.arrow((a, 2.85), (b, 2.85), color=ENTROPY, width=1.4, both=True)
    words(c, (a + b) / 2, 3.68, "gap 3.4", ENTROPY)
    words(c, 7.5, 0.4, "entropy of steam at 25 °C in J/(mol K)")
