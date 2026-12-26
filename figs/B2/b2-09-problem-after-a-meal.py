"""B2, Chapter 9: problem after a meal."""

import math

from _b2_09 import GREY, INK, SECOND, Graph, many, page
from chb.figlib import FULL, figure


@figure("b2-09-problem-after-a-meal", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two curves over ten hours after a meal, in percent of the value before. Curve P rises to 150 within an hour and is "
            "back near 100 after four hours. Curve Q rises slowly, has its top of 180 near four hours, and is still above 100 after "
            "ten hours.")
def problem_after_a_meal(c):
    page(c, FULL, 2.6)
    q = Graph(c, (0, 10), (0, 200), (1.6, 1.35, 11.3, 4.4), [0, 2, 4, 6, 8, 10], [0, 50, 100, 150, 200], "hours after the meal", "percent of the value before")
    c.segment(q(0, 100), q(10, 100), color=GREY, width=0.9, dash="dashed")
    for top, peak, ink, t, at in ((50, 0.9, INK, "P", (1.45, 160)), (80, 4.0, SECOND, "Q", (5.0, 190))):
        c.curve([q(h, y) for h, y in many(lambda h, top=top, peak=peak: 100 + top * (h / peak) ** 1.5 * math.exp(1.5 * (1 - h / peak)), 0, 10)], color=ink, width=2.0)
        c.text(q(*at), rf"\textbf{{{t}}}", gap=0, color=ink)
