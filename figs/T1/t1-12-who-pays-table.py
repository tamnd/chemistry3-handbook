"""T1, Chapter 12, Section 5. Six things that belong to a tonne of ammonia, and who pays, who decides and who knows. One colour for one
group of people."""

from _t1 import GONE, page
from _t1_12 import BILL, GREY, LAND, MASS, rect, tint, words

from chb.figlib import FULL, figure

H = 3.05
FIRM, FARM, VILLAGE, ALL = MASS, LAND, BILL, GONE
ROWS = [("natural gas", *[(["the firm"], FIRM)] * 3), ("wages", *[(["the firm"], FIRM)] * 3), ("repairs", *[(["the firm"], FIRM)] * 3),
        ("trucks at night", (["people at the road"], VILLAGE), (["the firm"], FIRM), (["people at the road"], VILLAGE)),
        ("carbon dioxide", (["everybody, for long"], ALL), (["the firm"], FIRM), (["the firm"], FIRM)),
        ("nitrate in a well", (["a village"], VILLAGE), (["many farmers"], FARM), (["the village, late"], VILLAGE))]


@figure("t1-12-who-pays-table", size=(FULL, H), kind="drawing",
        alt="A table with six rows and the columns who pays, who decides and who knows. Natural gas, wages and repairs: the firm in all three columns. Trucks at night: people at the road pay, the firm decides, people at the road know. Carbon dioxide: everybody pays, for a long time, the firm decides, the firm knows. Nitrate in a well: a village pays, many farmers decide, the village knows, late.")
def way(c):
    page(c, FULL, H)
    xs, y0, h = (3.35, 6.7, 10.05), 6.65, 0.98
    for x, name in zip(xs, ("who pays?", "who decides?", "who knows?"), strict=True):
        words(c, x + 1.6, y0 + 0.65, name, colour="mutedtext")
    for k, (name, *cells) in enumerate(ROWS):
        y = y0 - h * k - (0.3 if k > 2 else 0)
        words(c, 0.2, y - 0.2, name, pos="right", gap=0)
        for x, (lines, colour) in zip(xs, cells, strict=True):
            rect(c, x, y - 0.6, x + 3.2, y + 0.2, colour=colour, width=0.8, fill=tint(colour, 0.78))
            words(c, x + 1.6, y - 0.2, lines)
    c.segment((0.2, y0 - 3 * h + 0.24), (13.25, y0 - 3 * h + 0.24), color=GREY, width=0.8)
