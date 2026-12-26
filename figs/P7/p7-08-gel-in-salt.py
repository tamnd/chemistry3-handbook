"""P7, Chapter 8, fig:wal-gel-in-salt. A gel with fixed minus charges in salt water: 13 plus and 5 minus ions with 8 fixed charges, and 8 and 8."""

from _p7 import STRUT, page
from _p7_08 import BACK, chloride, fixed, places, potassium, thread, water

from chb.figlib import FULL, figure

INSIDE, OUTSIDE, FIXED = (13, 5), (8, 8), 8
assert INSIDE[0] - INSIDE[1] - FIXED == 0 and OUTSIDE[0] == OUTSIDE[1]


@figure("p7-08-gel-in-salt", size=(FULL, 2.9), kind="drawing",
        alt="Left a gel: four long threads carry eight squares with a minus. Between them are thirteen plus ions and five minus ions. Right, without a wall "
            "between, salt water with eight plus ions and eight minus ions. The sum of the charges is zero on both sides.")
def gel(c):
    page(c, FULL, 2.9)
    low, high, a, right = 1.7, 6.6, 7.0, 12.95
    water(c, 0.5, low, right, high)
    c.path([(0.5, low), (a, low), (a, high), (0.5, high)], closed=True, color=None, fill="black!4", layer=BACK)
    c.segment((a, low), (a, high), color="muted", width=0.9, dash="dashed")
    squares = []
    for k, y in enumerate((2.35, 3.6, 4.85, 6.05)):
        s = 1 if k % 2 else -1
        pts = [(0.55, y + 0.12 * s), (1.6, y - 0.18 * s), (2.9, y + 0.2 * s), (4.3, y - 0.18 * s), (5.6, y + 0.2 * s), (6.9, y - 0.05 * s)]
        thread(c, pts, 2.2)
        squares += [pts[1 if k % 2 else 2], pts[3 if k % 2 else 4]]
    for x, y in squares:
        fixed(c, x, y, 0.17)
    inner = places(sum(INSIDE), 0.8, low + 0.3, a - 0.3, high - 0.25, 0.72, 5, squares)
    outer = places(sum(OUTSIDE), a + 0.35, low + 0.3, right - 0.25, high - 0.25, 0.95, 8)
    for pts, n in ((inner, INSIDE[0]), (outer, OUTSIDE[0])):
        for i, (x, y) in enumerate(pts):
            (potassium if i < n else chloride)(c, x, y, 0.17)
    c.text((3.75, high), STRUT + "gel", pos="above", gap=1)
    c.text(((a + right) / 2, high), STRUT + "salt water", pos="above", gap=1)
    for x, words in ((3.75, r"$+13-5-8=0$"), ((a + right) / 2, r"$+8-8=0$")):
        c.text((x, 1.25), words)
    y = 0.55
    potassium(c, 1.7, y, 0.15)
    c.text((1.95, y), STRUT + "potassium", pos="right", gap=0)
    chloride(c, 4.85, y, 0.15)
    c.text((5.1, y), STRUT + "chloride", pos="right", gap=0)
    fixed(c, 7.75, y, 0.15)
    c.text((8.0, y), STRUT + "charge of a thread: it stays", pos="right", gap=0)
