"""F2, Chapter 4, fig:wei-three-displays. Check: which of three displays is ready to be written down?"""

from _f2_04 import PUSH, STEEL, WATER, display, jar, tint, up_arrows

from chb.figlib import FULL, figure


@figure("f2-04-check-three-displays", size=(FULL, 2.2), panels=3, kind="drawing",
        alt="Three balances with a jar inside. A: one door is open. B: the doors are closed and the jar is at 60 degrees, with air that rises "
            "from it. C: the doors are closed, and the jar and the room are at 20 degrees. The displays show 31.4159, 31.4082 and 31.4163 grams.")
def three_displays(a, b, d):
    for c, words, cap in ((a, "31.4159 g", "door open"), (b, "31.4082 g", "jar at 60 °C"), (d, "31.4163 g", "jar at 20 °C")):
        c.view(-2.6, 2.6, -0.1, 4.0)
        c.rounded_rect(-1.9, 0, 1.9, 0.95, 0.1, fill=tint(STEEL, 0.72), width=0.9)
        display(c, 0, 0.47, 2.9, 0.62, words)
        c.polygon([(-1.5, 0.95), (1.5, 0.95), (1.5, 3.6), (-1.5, 3.6)], fill=tint(WATER, 0.93), width=1.0)
        c.segment((0, 0.95), (0, 1.2), width=2.2, color=STEEL)
        c.rounded_rect(-0.8, 1.2, 0.8, 1.3, 0.05, fill=tint(STEEL, 0.4), width=0.7)
        jar(c, 0, 1.3, 0.9, 1.1, fill=0.5, lid=True, colour=PUSH if c is b else WATER)
        c.caption = cap
    a.path([(1.5, 1.05), (1.5, 3.5)], color="white", width=3.0)
    a.path([(1.5, 1.0), (2.35, 0.8), (2.35, 3.2), (1.5, 3.55)], closed=True, fill=tint(WATER, 0.85), width=0.9)
    up_arrows(b, (-0.85, 0.85), 1.5, 3.1)
