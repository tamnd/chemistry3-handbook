"""S14, Chapter 11, fig:gia-summary. Two questions about the net of carbon, and the properties that follow."""

from _s14_11 import CARBON, LINE, LONE, MARK, STEEL, STRUT, View, around, ball60, near, page, paint, sheet
from _s14_tags import box, link

from chb.figlib import FULL, figure


@figure("s14-11-summary-one-element", size=(FULL, 3.4), kind="map",
        alt="A map with two questions. Carbon at the top. First question, how many neighbours has each atom: 4 or 3. Second question, where does the net go. "
            "4 neighbours, in space: diamond, hard, no current. 3 neighbours, in a plane: graphite, splits into sheets, conducts along them. 3 neighbours, round a ball: C60, a molecule, it dissolves. A small picture stands over each name.")
def summary(c):
    page(c, FULL, 3.4)
    xs = (4.55, 8.0, 11.55)
    top = box(c, 8.0, 8.15, 2.6, 0.7, "carbon", CARBON, strong=True)
    four = box(c, xs[0], 6.65, 2.6, 0.7, "4 neighbours", MARK)
    three = box(c, 9.75, 6.65, 2.6, 0.7, "3 neighbours", LONE)
    link(c, top, four)
    link(c, top, three)
    ways = [box(c, x, 5.15, 2.7, 0.7, t, tone) for x, t, tone in zip(xs, ("in space", "in a plane", "round a ball"), (MARK, LONE, LONE), strict=True)]
    link(c, four, ways[0])
    link(c, three, ways[1])
    link(c, three, ways[2])
    middle = (0.0, 0.0, 0.0)
    pts = [middle, *around(0)]
    paint(c, View(xs[0], 3.75, 0.55, az=20, el=14), pts, [(0, k) for k in range(1, 5)], r=0.17, width=2.2, most=0.4)
    flat, links = sheet(3, 2)
    paint(c, View(xs[1], 3.75, 0.36, az=12, el=28), flat, links, r=0.1, width=1.6, most=0.4)
    ball = ball60()
    paint(c, View(xs[2], 3.75, 0.24, az=14, el=-22), ball, near(ball, 1.4), r=0.07, width=1.1, most=0.85, line=LINE)
    for x, name, first, second, tone in (
            (xs[0], "diamond", "hard", "no current", MARK), (xs[1], "graphite", "splits into sheets", "conducts along them", LONE), (xs[2], r"$\mathbf{C_{60}}$", "a molecule", "it dissolves", LONE)):
        c.text((x, 2.35), STRUT + rf"\textbf{{{name}}}")
        box(c, x, 1.15, 3.3, 1.3, [first, second], tone, strong=True)
    for y, words in ((6.65, ("How many", "neighbours?")), (5.15, ("Where does", "the net go?")), (1.15, ("So the", "solid is:"))):
        for k, t in enumerate(words):
            c.text((0.0, y + 0.23 - 0.46 * k), STRUT + t, pos="right", color=STEEL, gap=0)
