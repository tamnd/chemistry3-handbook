"""S13, Chapter 1, fig:ray-guess-b. All the plus in one small heavy place, with the electrons far outside."""

import math

from _s13_01 import PROTON, electron, figure, page


@figure("s13-01-guess-b-small-plus", size=(3.2, 1.75), kind="particles",
        alt="A circle with a dashed line for the size of the atom. In its middle is a small red spot with plus 6. Six electrons stand far "
            "from it, near the dashed line. The space between is empty.")
def small(c):
    page(c, 3.2, 1.75)
    x, y, r = 2.35, 2.2, 1.85
    c.circle((x, y), r, color="muted", width=0.8, dash="dashed", fill="white")
    c.circle((x, y), 0.13, color=PROTON, fill=PROTON, width=0.5)
    for i in range(6):
        a = math.radians(60 * i + 15)
        electron(c, x + 1.5 * math.cos(a), y + 1.5 * math.sin(a), 0.2)
    c.segment((x + 0.2, y + 0.05), (4.75, 3.05), color="muted", width=0.7)
    c.text((4.85, 3.2), "all the plus,", pos="right", gap=0, color=PROTON)
    c.text((4.85, 2.78), "+6, and the mass", pos="right", gap=0, color=PROTON)
    c.segment((x + 1.27, y - 1.06), (4.75, 1.3), color="muted", width=0.7)
    c.text((4.85, 1.3), "electrons: −6", pos="right", gap=0)
