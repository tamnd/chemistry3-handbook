"""F3, Chapter 11, fig:man-lab-round-of-the-water. The way of the salt water in one measurement: bottle, vessel, scale, and back through the funnel."""

from _f3_11 import IN, OUT, tint
from _f3_11_lab import WATER, cup, glasses, label, scale

from chb.figlib import FULL, figure


@figure("f3-11-lab-round-of-the-water", size=(FULL, 2.75), kind="apparatus",
        alt="A large open bottle with the label salt water, do not drink, stands in a bowl, with a funnel in its neck. Arrows go from the bottle to a measuring jug, from "
            "the jug to a cup on a kitchen scale, and from the cup back into the funnel. A crossed arrow from a drop of tap water shows that no tap water goes into the bottle. A pair of safety glasses is drawn above.")
def round_of_the_water(c):
    x = 3.2
    # the bowl with the bottle in it
    c.path([(x - 2.1, 1.3), (x - 1.5, 0.12), (x + 1.5, 0.12), (x + 2.1, 1.3)], width=1.1, fill="white")
    c.polygon([(x - 1.05, 0.2), (x + 1.05, 0.2), (x + 1.05, 2.0), (x - 1.05, 2.0)], fill=WATER, color=WATER, width=0.2)   # 1 litre in a bottle for 1.5 litres
    c.path([(x - 0.4, 3.2), (x - 1.05, 2.7), (x - 1.05, 0.2), (x + 1.05, 0.2), (x + 1.05, 2.7), (x + 0.4, 3.2)], width=1.0)
    label(c, x, 1.9)
    c.path([(x - 0.16, 2.95), (x - 0.16, 3.45), (x - 0.7, 4.05), (x + 0.7, 4.05), (x + 0.16, 3.45), (x + 0.16, 2.95)], closed=True, fill=tint(OUT, 0.75), color=OUT, width=0.9)
    c.text((x, -0.3), "large bottle in the bowl", pos="center", size="footnotesize")
    # your vessel: a jug
    v = 7.6
    c.polygon([(v - 0.7, 0.12), (v + 0.7, 0.12), (v + 0.76, 1.1), (v - 0.76, 1.1)], fill=WATER, color=WATER, width=0.2)
    c.path([(v - 0.86, 2.0), (v - 0.7, 0.12), (v + 0.7, 0.12), (v + 0.84, 2.0)], width=1.0)
    c.path([(v + 0.82, 1.7), (v + 1.2, 1.6), (v + 1.15, 0.85), (v + 0.76, 0.8)], width=1.0)
    for k in range(4):
        c.segment((v - (0.74 + 0.03 * k), 0.55 + 0.36 * k), (v - 0.38, 0.55 + 0.36 * k), width=0.6)
    c.text((v, -0.3), "your vessel", pos="center", size="footnotesize")
    # the scale
    s = 11.6
    cup(c, s, scale(c, s, 0.12, "mass"))
    c.text((s, -0.3), "scale", pos="center", size="footnotesize")
    # the round
    c.arrow((x + 1.4, 2.35), (v - 1.05, 1.75), color=IN, width=1.2)
    c.text((5.55, 2.4), "1", pos="center", color=IN)
    c.arrow((v + 1.4, 1.5), (s - 1.0, 1.75), color=IN, width=1.2)
    c.text((9.8, 1.98), "2", pos="center", color=IN)
    c.path([(s, 2.45), (s, 4.55), (x + 0.12, 4.55), (x + 0.12, 4.2)], color=IN, width=1.2, arrow="->")
    c.text((7.6, 4.85), "3  back through the funnel", pos="center", color=IN)
    # no tap water
    c.path([(0.55, 4.75), (0.75, 4.35), (0.7, 4.12), (0.55, 4.05), (0.4, 4.12), (0.35, 4.35)], closed=True, fill="white", color=OUT, width=1.0)
    c.arrow((0.95, 4.3), (x - 0.8, 4.2), color=OUT, width=1.1)
    c.segment((1.4, 4.0), (1.85, 4.5), color=OUT, width=1.6)
    c.segment((1.4, 4.5), (1.85, 4.0), color=OUT, width=1.6)
    c.text((0.1, 3.7), "no tap water", pos="right", gap=0, size="footnotesize", color=OUT)
    glasses(c, 1.1, 5.55)
    c.view(0, 13.2, -0.55, 5.9)
