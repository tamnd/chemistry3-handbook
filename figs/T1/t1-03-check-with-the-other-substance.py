"""T1, Chapter 3, Section 3. The table of the sea water. The row that was not used is the row that tests."""

from _t1 import BACK, WATER, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 1.95
FRESH = 30000 / 64.5
BRINE = 1000 - FRESH
SALT = (35.0, 0.0005 * FRESH, 0.065 * BRINE)
SUM = (1000.0, FRESH, BRINE)
WATERS = tuple(a - b for a, b in zip(SUM, SALT))
assert abs(WATERS[0] - WATERS[1] - WATERS[2]) < 1e-9
assert [f"{v:.1f}" for v in WATERS] == ["965.0", "464.9", "500.1"] and [f"{v:.2f}" for v in SALT] == ["35.00", "0.23", "34.77"]


@figure("t1-03-check-with-the-other-substance", size=(FULL, H), kind="drawing",
        alt="A table in kilograms with the columns sea water, fresh water and brine. Salt: 35.00, 0.23, 34.77, used. Sum: 1000.0, 465.1, 534.9, used. Water: 965.0, 464.9, 500.1, in a blue row with the words not used, so it can test.")
def way(c):
    page(c, FULL, H)
    h = 0.75
    t = Table(c, [[f"{v:.2f}" for v in SALT], [f"{v:.1f}" for v in SUM], [f"{v:.1f}" for v in WATERS]], head=["1 sea water", "2 fresh water", "3 brine"],
              left=["salt", "sum", "water"], at=(1.6, 4.35), height=h, widths=[2.4, 2.4, 2.0])
    y = t.y(2)
    c.path([(0.35, y - h / 2 + 0.04), (13.2, y - h / 2 + 0.04), (13.2, y + h / 2 - 0.04), (0.35, y + h / 2 - 0.04)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    words(c, 8.75, t.y(0), "used for the answer", pos="right", colour="mutedtext")
    words(c, 8.75, t.y(1), "used for the answer", pos="right", colour="mutedtext")
    words(c, 8.75, y, "not used, so it can test", pos="right")
    words(c, 5.0, 0.6, "965.0 = 464.9 + 500.1, in kilograms")
