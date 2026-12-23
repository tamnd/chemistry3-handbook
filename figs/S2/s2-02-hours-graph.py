"""S2, Chapter 2, fig:thw-hours-graph. A row of hours for each of the four places: 2, 4, 8 and more than 10."""

from _s2 import CM, INK, Art, box, page
from _s2_02 import hour, icon

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-hours-graph", size=(FULL, 2.7), kind="graph",
        alt=("A chart with four rows of small yellow clocks. Each clock is one hour. The window has 2 clocks, the table 4, the cellar 8. "
             "The refrigerator has 10 clocks and an arrow after them, because the ice lasts longer than ten hours."))
def hours_graph(c):
    page(c, FULL, 2.7)
    a, h = Art(c), (CM * 2.7 - 0.1) / 4
    for k, (place, n) in enumerate((("window", 2), ("table", 4), ("cellar", 8), ("refrigerator", 10))):
        y = 0.05 + (3 - k) * h
        a.shape(box(0.05, y + 0.06, CM * FULL - 0.05, y + h - 0.06, 0.2), "#FFFFFF" if k % 2 else "#FFF6E3", "#C9B99C", 1.0)
        icon(Art(c, (0.95, y + h / 2), 0.72), place)
        c.text((2.85, y + h / 2), place, size="large", color=INK)
        for i in range(n):
            hour(Art(c, (4.75 + 0.8 * i, y + h / 2), 0.35))
        if n == 10:
            a.stroke([(12.4, y + h / 2), (12.95, y + h / 2)], INK, 2.4, soft=False)
            a.shape([(12.9, y + h / 2 + 0.17), (12.9, y + h / 2 - 0.17), (13.22, y + h / 2)], INK, INK, 0.8)
