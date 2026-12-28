"""T4, Chapter 9, fig:crk-cold-train. Six columns: four in a row that sort by the number of carbon atoms, and two at the side that sort alkene from alkane."""

from _t4_09 import FULL, GONE, GOOD, MASS, ROUND, STEAM, arrow, figure, page, says, tint, words

H = 3.45


def tower(c, x, y, n, ink):
    """A column with its middle at (x, y), 2.1 cm high, with its number."""
    c.rounded_rect(x - 0.32, y - 1.05, x + 0.32, y + 1.05, 0.2, fill=tint(ink, 0.8), color=ink, width=1.2)
    for k in (-3, -2, 2, 3):
        c.segment((x - 0.32, y + 0.25 * k), (x + 0.32, y + 0.25 * k), color=ink, width=0.6)
    words(c, x, y, str(n))


@figure("t4-09-cold-train", size=(FULL, H), kind="drawing",
        alt="Four columns in a row and two above them. Column 1 sends hydrogen and methane to the top. Column 2 sends the molecules with two carbon atoms "
            "up to column 3, which parts ethene from ethane. Column 4 sends those with three up to column 5, which parts propene from propane. Column 6 "
            "parts four carbon atoms from five and more.")
def views(c):
    page(c, FULL, H)
    row, up = 2.25, 6.15
    xs = [2.2, 4.9, 8.2, 11.4]
    for x, n in zip(xs, (1, 2, 4, 6), strict=True):
        tower(c, x, row, n, MASS)
    arrow(c, [(1.0, row), (1.85, row)])
    words(c, 0.6, row + 0.55, ["from the", "quench"])
    for a, b in zip(xs, xs[1:], strict=False):
        arrow(c, [(a, row - 1.05), (a, row - 1.45), (a + 0.95, row - 1.45), (a + 0.95, row), (b - 0.35, row)])
    arrow(c, [(xs[0], row + 1.05), (xs[0], 4.3)], "gone")
    words(c, xs[0], 4.75, ["hydrogen", "and methane"], colour=GONE)
    for x, n, top, low in ((xs[1], 3, "ethene", "ethane"), (xs[2], 5, "propene", "propane")):
        z = x + 1.35
        arrow(c, [(x, row + 1.05), (x, up), (z - 0.35, up)])
        tower(c, z, up, n, STEAM)
        words(c, x - 0.12, 3.75, ["two", "carbons"] if n == 3 else ["three", "carbons"], pos="left")
        arrow(c, [(z, up + 1.05), (z, 7.85), (z + 0.9, 7.85)], colour=GOOD)
        words(c, z + 1.0, 7.85, top, pos="right", colour=GOOD)
        arrow(c, [(z, up - 1.05), (z, 4.65), (z + 0.55, 4.65)], colour=ROUND if n == 3 else MASS)
        words(c, z + 0.62, 4.65, low, pos="right", colour=ROUND if n == 3 else MASS)
    x = xs[3]
    arrow(c, [(x, row + 1.05), (x, 3.75), (x + 0.6, 3.75)])
    words(c, x + 0.1, 4.2, "four carbons", pos="right")
    arrow(c, [(x, row - 1.05), (x, row - 1.45), (x + 0.6, row - 1.45)])
    words(c, x + 0.65, row - 1.35, ["five and", "more"], pos="right")
    words(c, 0.3, 7.9, "top: the lighter part", pos="right")
    words(c, 0.3, 7.4, "bottom: the heavier", pos="right")
    says(c, 13.2, 0.2, "drawn without a scale")
