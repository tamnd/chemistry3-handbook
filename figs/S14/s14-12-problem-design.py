"""S14, Chapter 12, fig:des-problem-design. The job card of a problem: the piece that holds a hot wire."""

import math

from _s14_12 import MARK, PAPER, page

from chb.figlib import FULL, figure

MUST = ("It stays solid at 1,000 °C.", "No current goes through it.", "Water vapour does not harm it.", "It can be a little brittle.")


@figure("s14-12-problem-design", size=(FULL, 1.75), kind="drawing",
        alt="At the left a hot wire in a spiral hangs in a frame made of small light pieces. At the right a job card: the piece stays solid at 1000 degrees, no current goes through it, water "
            "vapour does not harm it, and it can be a little brittle.")
def job(c):
    page(c, FULL, 1.75)
    for x in (0.7, 3.0, 5.3):
        c.rounded_rect(x - 0.22, 1.2, x + 0.22, 3.4, 0.08, color="#6B7280", width=1.0, fill="#F3F4F6")
    for x0 in (0.92, 3.22):
        n = 160
        c.path([(x0 + 1.86 * k / n, 2.3 + 0.42 * math.sin(2 * math.pi * 7 * k / n)) for k in range(n + 1)], color="#EA580C", width=1.7)
    c.text((1.85, 3.2), "hot wire", pos="center", size="footnotesize")
    c.text((3.0, 1.2), "the piece that holds it", pos="below", gap=5, size="footnotesize")
    c.rounded_rect(6.6, 0.25, 13.3, 4.2, 0.1, color=MARK, width=1.0, fill=PAPER)
    c.text((6.9, 3.75), r"\strut \textbf{Job card}", pos="right", gap=0)
    for k, t in enumerate(MUST):
        y = 3.05 - 0.72 * k
        c.path([(6.95, y - 0.13), (7.21, y - 0.13), (7.21, y + 0.13), (6.95, y + 0.13)], closed=True, color="ink", width=0.8, fill="white")
        c.text((7.45, y), r"\strut " + t, pos="right", gap=0)
