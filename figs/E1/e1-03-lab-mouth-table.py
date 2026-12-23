"""E1, Chapter 3, fig:tee-lab-table. The nine measured rows with an empty column for the reader."""

from _e1 import page, tint
from _e1_03 import ACID, CALCIUM, STRUT, TABLE

from chb.figlib import FILL, FULL, figure

SHOW = ("0.101", "0.247", "0.718", "1.375", "1.383", "2.835", "7.719", "14.73", "36.42")
assert [float(s) for s in SHOW] == [r[1] for r in TABLE]


@figure("e1-03-lab-mouth-table", size=(FULL, 3.0), kind="drawing",
        alt="A table with nine rows. The pH falls from 6.390 to 3.765 and the calcium rises from 0.101 to 36.42 millimoles in a litre. A third column for the logarithm is empty.")
def table(c):
    page(c, FULL, 3.0)
    for x, t in ((1.7, "pH"), (5.2, "calcium, mmol/L"), (10.3, "log of the calcium, yours")):
        c.text((x, 7.15), STRUT + t)
    c.segment((0.3, 6.8), (13.1, 6.8), color="ink", width=0.8)
    for k, (p, _, _) in enumerate(TABLE):
        y = 6.4 - 0.72 * k
        s = (p - 3.5) / 3.2
        c.path([(0.3, y - 0.36), (3.1, y - 0.36), (3.1, y + 0.36), (0.3, y + 0.36)], closed=True, color=None, fill=tint(ACID, 0.6 + 0.36 * s), layer=FILL)
        c.path([(3.1, y - 0.36), (7.3, y - 0.36), (7.3, y + 0.36), (3.1, y + 0.36)], closed=True, color=None, fill=tint(CALCIUM, 0.6 + 0.36 * s), layer=FILL)
        c.text((1.7, y), STRUT + f"{p:.3f}")
        c.text((5.2, y), STRUT + SHOW[k])
        c.path([(8.3, y - 0.24), (12.3, y - 0.24)], color="muted", width=0.6, dash="dotted")
