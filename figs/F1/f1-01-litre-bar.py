"""F1, Chapter 1, fig:uni-litre-bar. A piston that moves out by one litre against 1 bar, and the work of 100 J."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import WIDE, figure, tint


@figure("f1-01-litre-bar", size=(WIDE, 2.1), kind="drawing",
        alt="A cylinder that lies on its side with a gas on the left. A dashed line shows where the piston was. The piston stands farther "
            "right, and the new room between the two places is marked as 1 litre. Arrows from the right show the air pressing with 1 bar. "
            "Below: 1 litre times 1 bar is 100 joules.")
def litre_bar(c):
    c.fixed = 1.0
    c.polygon([(0.1, 0.1), (3.6, 0.1), (3.6, 2.5), (0.1, 2.5)], fill=tint(NUMBER, 0.8), color="none", width=0)
    c.polygon([(3.6, 0.1), (6.2, 0.1), (6.2, 2.5), (3.6, 2.5)], fill=tint(WHOLE, 0.75), color="none", width=0)
    c.path([(8.4, 2.55), (0.05, 2.55), (0.05, 0.05), (8.4, 0.05)], color="ink", width=1.6)
    c.segment((3.6, 0.1), (3.6, 2.5), color="muted", width=1.2, dash="dashed")
    c.polygon([(6.2, 0.1), (6.6, 0.1), (6.6, 2.5), (6.2, 2.5)], fill="#C9CED3", color="ink", width=1.0)
    c.text((1.8, 1.3), "gas", pos="center")
    c.text((4.9, 1.3), "1 L", pos="center", color=WHOLE)
    for y in (0.55, 1.3, 2.05):
        c.arrow((8.1, y), (6.7, y), color=UNIT, width=1.4)
    c.text((8.3, 1.3), "1 bar", pos="right", gap=0, color=UNIT)
    c.arrow((3.6, 3.0), (6.2, 3.0), color="ink", width=1.2)
    c.text((4.9, 3.45), "moved out", pos="center")
    c.text((0.1, -0.7), r"1 L $\times$ 1 bar $=$ 100 J", pos="right", gap=0)
