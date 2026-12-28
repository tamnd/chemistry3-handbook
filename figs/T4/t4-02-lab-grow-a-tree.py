"""T4, Chapter 2, fig:fed-lab-grow-a-tree. The finished sheet: strips of paper with five millimetres for each million tonnes."""

from _t4_02 import BACK, ETHENE97, FULL, GREY, MASS, figure, page, rect, words


@figure("t4-02-lab-grow-a-tree", size=(FULL, 3.0), kind="drawing",
        alt="A sheet of paper with five strips glued side by side. Together they are as wide as the trunk. The strips are 61, 13, 10, 8 and 17 millimetres wide. A scale shows 5 millimetres for one million tonnes.")
def views(c):
    page(c, FULL, 3.0)
    rect(c, 0.3, 0.3, 9.7, 7.2, colour=GREY, fill="#FFFFFF", k=0, width=1.0, layer=BACK)
    s = 0.24
    whole, parts = ETHENE97
    y = 0.75 + s * whole
    rect(c, 0.6, 0.75, 2.6, y, colour=MASS, fill=MASS, k=0.5)
    words(c, 1.6, (0.75 + y) / 2, ["trunk", "109 mm"], colour="#FFFFFF")
    for (name, m), k in zip(parts, (0.6, 0.7, 0.6, 0.7, 0.85), strict=True):
        rect(c, 2.75, y - s * m, 9.4, y, colour=MASS, fill=MASS, k=k)
        words(c, 3.0, y - s * m / 2, f"{name}, {5 * m:.0f} mm", pos="right")
        y -= s * m
    words(c, 11.7, 6.2, ["5 mm for each", "million tonnes"])
    c.segment((11.7 - 2.5 * s, 5.2), (11.7 + 2.5 * s, 5.2), color="ink", width=1.6)
    for e in (-2.5, 2.5):
        c.segment((11.7 + e * s, 5.05), (11.7 + e * s, 5.35), color="ink", width=1.2)
    words(c, 11.7, 4.65, "25 mm on your sheet")
    words(c, 11.7, 2.6, ["Together the strips", "are as wide", "as the trunk."], colour="mutedtext")
