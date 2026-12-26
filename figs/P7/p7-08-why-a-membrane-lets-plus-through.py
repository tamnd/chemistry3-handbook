"""P7, Chapter 8, fig:wal-plus-goes-through. A sheet with fixed minus charges between two waters."""

from _p7 import ANION, CATION, STRUT, page
from _p7_08 import BACK, MARK, chloride, fixed, places, potassium, thread, water

from chb.figlib import FULL, figure


@figure("p7-08-why-a-membrane-lets-plus-through", size=(FULL, 2.8), kind="drawing",
        alt="A thick sheet stands between two waters. In it are fifteen squares with a minus on threads, and a plus ion beside each of them. Arrows show plus ions "
            "going from one square to the next, from left to right. A minus ion comes to the left face, and its arrow turns back.")
def sheet(c):
    page(c, FULL, 2.8)
    low, high, a, b = 1.45, 6.3, 3.9, 9.6
    water(c, 0.4, low, a, high)
    water(c, b, low, 13.05, high)
    c.path([(a, low), (b, low), (b, high), (a, high)], closed=True, color="muted", width=0.8, fill="black!4", layer=BACK)
    rows, columns = (2.1, 3.85, 5.6), (4.5, 5.6, 6.75, 7.9, 9.0)
    for y in rows:
        thread(c, [(x + d, y - 0.42 + 0.1 * (-1) ** k) for k, (x, d) in enumerate(zip((3.95, *columns, 9.55), (0,) * 7, strict=True))], 2.0)
        for x in columns:
            fixed(c, x, y - 0.42, 0.16)
            potassium(c, x, y, 0.16)
        for p, q in zip(columns, columns[1:], strict=False):
            if (rows.index(y) + columns.index(p)) % 2 == 0:
                c.arrow((p + 0.2, y + 0.08), (q - 0.2, y + 0.08), color=CATION, width=1.2, layer=MARK)
    c.arrow((9.2, 3.93), (10.2, 3.93), color=CATION, width=1.2, layer=MARK)
    c.arrow((3.2, 2.18), (4.28, 2.18), color=CATION, width=1.2, layer=MARK)
    potassium(c, 3.0, 2.1, 0.16)
    chloride(c, 2.75, 4.7, 0.16)
    c.path([(2.95, 4.72), (3.5, 4.8), (3.72, 4.62), (3.5, 4.42), (3.0, 4.32)], color=ANION, width=1.2, arrow="->", smooth=True, layer=MARK)
    taken = [(3.0, 2.1), (2.75, 4.7), (3.4, 4.6), (3.6, 2.1), (2.6, 4.3)]
    left = places(5, 0.7, low + 0.3, a - 0.6, high - 0.3, 1.0, 6, taken)
    right = places(6, b + 0.8, low + 0.3, 12.8, high - 0.3, 1.0, 9, [(10.1, 3.9)])
    for k, (x, y) in enumerate(left):
        (potassium if k < 2 else chloride)(c, x, y, 0.16)
    for k, (x, y) in enumerate(right):
        (potassium if k < 3 else chloride)(c, x, y, 0.16)
    c.text(((0.4 + a) / 2, high), STRUT + "salt water", pos="above", gap=1)
    c.text(((a + b) / 2, high), STRUT + "sheet", pos="above", gap=1)
    c.text(((b + 13.05) / 2, high), STRUT + "salt water", pos="above", gap=1)
    y = 0.75
    potassium(c, 0.9, y, 0.15)
    c.text((1.15, y), STRUT + "plus ion: goes through", pos="right", gap=0)
    chloride(c, 5.6, y, 0.15)
    c.text((5.85, y), STRUT + "minus ion: stays out", pos="right", gap=0)
    fixed(c, 9.9, y, 0.15)
    c.text((10.15, y), STRUT + "fixed charge", pos="right", gap=0)
