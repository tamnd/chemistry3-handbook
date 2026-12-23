"""A1, Chapter 1, fig:qst-check-plan. Three places that wait for a plan: a belt, a field, a wall of boxes."""

from _a1 import STRUT, page
from _a1_01 import EDGE, GRAIN, pack

from chb.figlib import FULL, figure

ROWS, COLUMNS = 10, 20
assert ROWS * COLUMNS == 200


@figure("a1-01-check-which-plan", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Three pictures. A: maize runs on a belt and falls from its end into a ship; how much poison is in the cargo? B: a field with one wet corner; how "
            "much nitrate is in the field? C: a wall of 200 equal boxes; do the tablets have the right mass?")
def places(c):
    page(c, FULL, 1.9)
    c.rounded_rect(0.2, 2.75, 3.35, 3.15, 0.2, fill="#9CA3AF", color="#374151", width=1.0)
    for x in (0.4, 1.77, 3.15):
        c.circle((x, 2.95), 0.13, n=20, fill="#E5E7EB", color="#374151", width=0.8)
    for x, y, r in pack([0.07] * 95, lambda x, y, r: True, (0.3, 3.23, 3.3, 3.5), 2, tries=9000):
        c.circle((x, y), r, n=12, fill=GRAIN, color=EDGE, width=0.35)
    for x, y, r in pack([0.07] * 26, lambda x, y, r: abs(x - 3.6) < 0.16, (3.4, 1.65, 3.8, 3.2), 5, tries=9000):
        c.circle((x, y), r, n=12, fill=GRAIN, color=EDGE, width=0.35)
    c.arrow((0.7, 3.85), (2.6, 3.85), color="muted", width=1.2)
    c.path([(2.75, 1.9), (2.95, 1.45), (4.05, 1.45), (4.25, 1.9)], color="#374151", width=1.4)
    c.polygon([(5.1, 1.45), (8.5, 1.45), (8.5, 4.1), (5.1, 4.1)], fill="#D9CFA3", color="#7A6A3A", width=1.0)
    c.path([(7.2, 4.1), (7.1, 3.6), (7.45, 3.2), (7.95, 3.05), (8.5, 2.75), (8.5, 4.1)], closed=True, color=None, fill="#8FB3C7", smooth=False)
    for i in range(6):
        c.segment((5.1, 1.9 + 0.38 * i), (8.5 if i < 3 else 7.1, 1.9 + 0.38 * i), color="#B9AC74", width=0.7)
    c.text((7.9, 3.65), STRUT + "wet")
    w, h = 3.5 / COLUMNS, 2.65 / ROWS
    for i in range(COLUMNS):
        for j in range(ROWS):
            x, y = 9.6 + w * i, 1.45 + h * j
            c.polygon([(x + 0.01, y + 0.01), (x + w - 0.01, y + 0.01), (x + w - 0.01, y + h - 0.01), (x + 0.01, y + h - 0.01)], fill="#E7D3AE", color="#7A5B22", width=0.4)
    for x, a, b in ((2.1, "A", "How much poison?"), (6.8, "B", "The mean of the field?"), (11.35, "C", "Do the tablets hold 500 mg?")):
        c.text((x, 0.95), STRUT + a)
        c.text((x, 0.4), STRUT + b, color="mutedtext")
