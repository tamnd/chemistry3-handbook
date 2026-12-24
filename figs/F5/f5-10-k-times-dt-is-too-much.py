"""F5, Chapter 10: the quick chance k dt and the true chance against the length of a step."""

import math

from _f5_10 import BAD, CHOSEN, LN2, Frame, page, says

from chb.figlib import FULL, figure


@figure("f5-10-k-times-dt-is-too-much", size=(FULL, 2.7), kind="graph",
        alt="The chance to go in one step against the length of the step, up to 20 minutes. A dashed straight line rises from 0 and passes 1 at 14.4 "
            "minutes, into a shaded strip that is marked as no chance at all. The true curve bends, has 0.5 at ten minutes and 0.75 at twenty. "
            "At ten minutes the straight line has 0.69.")
def quick(c):
    page(c, FULL, 2.7)
    box = (1.2, 1.05, 13.2, 6.15)
    f = Frame(c, box, (0, 20), (0, 1.45))
    c.polygon([f(0, 1), f(20, 1), f(20, 1.45), f(0, 1.45)], color="#F3D6DC", width=0.3, fill="#FBECEF")
    f = Frame(c, box, (0, 20), (0, 1.45), (0, 5, 10, 15, 20), (0, 0.25, 0.5, 0.75, 1), xlabel="length of one step in minutes", ylabel="chance to go in one step")
    f.line([(0, 0), (20, 2 * LN2)], color=BAD, width=1.5, dash="dashed")
    f.function(lambda t: 1 - math.exp(-LN2 * t / 10), 0, 20, color=CHOSEN, width=2.0)
    for t, y, color, words, where in ((10, 0.5, CHOSEN, "0.50", (0.12, -0.32)), (10, LN2, BAD, "0.69", (-0.85, 0.22)), (20, 0.75, CHOSEN, "0.75", (-0.75, -0.36))):
        x, h = f(t, y)
        c.circle((x, h), 0.08, n=20, color=color, width=0.8, fill=color)
        says(c, x + where[0], h + where[1], words, color=color)
    says(c, 1.6, 5.35, "more than 1 is no chance", color=BAD)
    says(c, *f(15.2, 0.88), "quick answer", color=BAD)
    says(c, *f(14.2, 0.5), "true chance", color=CHOSEN)
