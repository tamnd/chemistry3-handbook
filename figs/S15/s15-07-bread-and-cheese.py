"""S15, Chapter 7, fig:run-bread-and-cheese. A table with eleven slices of bread and four slices of cheese."""

from _s15 import page
from _s15_07 import CRUST, bread, cheese

from chb.figlib import FILL, FULL, figure, tint

COLOURS = "real"


@figure("s15-07-bread-and-cheese", size=(FULL, 1.9), kind="drawing",
        alt="A table seen from above. On a board lie eleven slices of bread in two rows, six and five. On a smaller board beside it lie four slices of cheese, two by two.")
def f(c):
    page(c, FULL, 1.9)
    c.path([(0.1, 0.1), (13.35, 0.1), (13.35, 4.7), (0.1, 4.7)], closed=True, color=None, fill=tint(CRUST, 0.88), layer=FILL)
    c.rounded_rect(0.5, 0.45, 8.9, 4.35, 0.25, width=0.9, fill=tint(CRUST, 0.62))
    c.rounded_rect(9.6, 0.45, 12.95, 4.35, 0.25, width=0.9, fill=tint(CRUST, 0.62))
    for k in range(11):
        bread(c, 1.4 + 1.32 * (k % 6) + (0.66 if k > 5 else 0), 3.35 - 1.85 * (k // 6), 1.15)
    for k in range(4):
        cheese(c, 10.45 + 1.65 * (k % 2), 3.35 - 1.85 * (k // 2), 1.45)
