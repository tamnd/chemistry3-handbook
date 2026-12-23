"""S13, Chapter 2, fig:foi-four-steps. The experiment of 1913 from above, in four pictures. The box with no air is left out."""

import math

from _s13 import page  # noqa: F401
from _s13_02 import BACKWAY, COUNT, GOLD, LEAD, PROTON, tube

from chb.figlib import FULL, figure, tint

SHOWN = (15, 60, 150)
assert [COUNT[a] for a in SHOWN] == [132000, 477, 33.1]


@figure("s13-02-experiment-in-four-steps", size=(FULL, 1.75), panels=4, kind="drawing",
        alt="Four pictures from above. 1: a source in a block of lead sends a narrow beam. 2: a thin gold foil stands in the "
            "beam. 3: a microscope with a screen turns around the foil. 4: a table of the counts at 15, 60 and 150 degrees: "
            "132,000, 477 and 33.")
def four_steps(*panels):
    for k, c in enumerate(panels):
        c.view(0, 6.2, 0.0, 6.6)
        c.caption = ("a beam", "a foil", "a screen that turns", "a count for each angle")[k]
        if k < 3:
            c.polygon([(0.1, 2.5), (1.5, 2.5), (1.5, 3.17), (0.7, 3.17), (0.7, 3.43), (1.5, 3.43), (1.5, 4.1), (0.1, 4.1)],
                      fill=tint(LEAD, 0.5), color=LEAD, width=0.8)
            c.circle((0.8, 3.3), 0.13, fill="#A16207", color=None)
            c.arrow((0.95, 3.3), (5.9 if k < 1 else 3.1 if k == 2 else 5.9, 3.3), color=PROTON, width=1.1)
        if k in (1, 2):
            c.segment((3.2, 2.3), (3.2, 4.3), color=GOLD, width=2.4)
    c = panels[2]
    c.arc((3.2, 3.3), 1.95, -150, 160, color="muted", width=0.5, dash="dashed")
    for a, colour in ((15, "#475569"), (60, "#475569"), (135, BACKWAY)):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((3.2, 3.3), (3.2 + 1.45 * u, 3.3 + 1.45 * v), color=colour, width=0.9)
        tube(c, 3.2 + 1.55 * u, 3.3 + 1.55 * v, a, 1.25, 0.2, colour)
    c = panels[3]
    c.text((1.4, 5.4), "angle", pos="center")
    c.text((4.3, 5.4), "count", pos="center")
    c.segment((0.4, 4.9), (5.8, 4.9), color="ink", width=0.7)
    for j, a in enumerate(SHOWN):
        c.text((1.4, 4.2 - 1.05 * j), f"{a}°", pos="center")
        c.text((4.3, 4.2 - 1.05 * j), ("132,000", "477", "33")[j], pos="center")
