"""S2, Chapter 1, fig:pud-lab-star-chart. The chart of the lab: four clocks at 15, 30, 45 and 60 minutes, a row for each star, and empty boxes to draw in."""

from _s2 import CM, INK, Art, bowl_over, box, page, star, tray
from _s2_01 import quarter

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-lab-star-chart", size=(FULL, 3.0), kind="drawing",
        alt="A chart. On its top stand four clocks. They show a quarter of an hour, half an hour, three quarters and a whole hour in yellow. The first row "
            "begins with a star on a tray. The second row begins with a star under a clear bowl. Each row has four empty boxes.")
def lab_star_chart(c):
    page(c, FULL, 3.0)
    a = Art(c)
    h = CM * 3.0
    w, x0, r = 2.52, 3.3, 2.5
    for k in range(4):
        x = x0 + k * w
        quarter(Art(c, (x + w / 2 - 0.05, h - 1.05), 0.88), k + 1)
        for row in (0, 1):
            a.shape(box(x + 0.05, 0.1 + row * (r + 0.15), x + w - 0.15, 0.1 + row * (r + 0.15) + r, 0.15), "#FFFFFF", INK, 1.5)
    for row in (0, 1):
        y = 0.1 + row * (r + 0.15)
        a.shape(box(0.1, y, x0 - 0.15, y + r, 0.15), "#FFF6E3", INK, 1.5)
        tray(Art(c, (1.6, y + 1.15)), 1.35, 0.9)
        star(Art(c, (1.6, y + 1.13), 0.72))
        if row == 0:
            bowl_over(Art(c, (1.6, y + 0.97)), 1.02)
