"""S2, Chapter 2, fig:thw-lab-cups-chart. The chart of the lab: three empty narrow cups to colour in."""

from _s2 import CM, INK, Art, box, page
from _s2_02 import cup, cup_in_sock, icon

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-lab-cups-chart", size=(FULL, 3.2), kind="drawing",
        alt=("A chart with three columns. On top stand a bare cup with ice, a cup in a red sock, and a cup with ice beside a refrigerator. "
             "Under each one stands a tall narrow cup that is empty."))
def lab_cups_chart(c):
    page(c, FULL, 3.2)
    a, h, w = Art(c), CM * 3.2, (CM * FULL - 0.1) / 3
    for k in range(3):
        x = 0.05 + k * w
        a.shape(box(x + 0.05, h - 2.85, x + w - 0.05, h - 0.05, 0.2), "#FFF6E3", INK, 1.5)
        a.shape(box(x + 0.05, 0.05, x + w - 0.05, h - 3.0, 0.2), "#FFFFFF", INK, 1.5)
        m = x + w / 2
        if k == 1:
            cup_in_sock(Art(c, (m - 0.35, h - 2.5), 0.88))
        else:
            cup(Art(c, (m - (0.75 if k else 0), h - 2.5), 1.0), 0.75, 1.8, ice=0.0)
        if k == 2:
            icon(Art(c, (m + 0.95, h - 1.4), 1.25), "refrigerator")
        z = Art(c, (m, 0.5), 1.0)
        z.shape([(-0.75, 0), (0.75, 0), (0.95, 4.1), (-0.95, 4.1)], "#FFFFFF", None)
        z.stroke([(-0.95, 4.1), (-0.75, 0), (0.75, 0), (0.95, 4.1)], INK, 2.2, soft=False)
