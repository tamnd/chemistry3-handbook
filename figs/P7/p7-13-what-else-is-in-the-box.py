"""P7, Chapter 13, fig:pwr-what-else-is-in-the-box. One layer of a lithium-ion cell with all that it carries."""

from _p7_13 import BACK, CARBON, METAL, OXIDE, STRUT, box, page, tint

from chb.figlib import FULL, MARK, figure
from chb.figlib import elements as el

COLOURS = "real"


@figure("p7-13-what-else-is-in-the-box", size=(FULL, 2.6), kind="apparatus",
        alt="A sandwich from left to right: a thin sheet of copper, a layer of graphite grains with thick borders, a wall with pores, a layer of oxide grains with thick borders, a sheet of aluminium. "
            "Pale liquid fills all gaps. Each part has its name, and a frame around all is the case.")
def layers(c):
    page(c, FULL, 2.6)
    y0, y1 = 1.55, 5.0
    box(c, 0.9, y0 - 0.3, 12.55, y1 + 0.3, colour="ink", width=1.6)
    box(c, 1.35, y0, 12.1, y1, colour=None, fill=tint("#1F6FB8", 0.86), layer=BACK)
    box(c, 1.05, y0, 1.35, y1, fill=el.colour("Cu"))
    box(c, 12.1, y0, 12.4, y1, fill="#C9CED6")
    box(c, 6.1, y0, 7.0, y1, colour="muted", fill="white", width=0.6)
    for i in range(3):
        for k in range(7):
            c.circle((6.3 + 0.25 * i, y0 + 0.28 + 0.48 * k + (0.2 if i == 1 else 0)), 0.07, color=None, fill=tint("#1F6FB8", 0.6), layer=MARK)
    for x, colour, k in ((1.93, CARBON, 0.45), (7.75, OXIDE, 0.6)):
        for i in range(4):
            for j in range(3 if i % 2 else 4):
                cx, cy = x + 1.2 * i, y0 + 0.5 + 0.82 * j + (0.41 if i % 2 else 0)
                c.path([(cx + dx, cy + dy) for dx, dy in ((-0.42, -0.08), (-0.2, -0.32), (0.22, -0.3), (0.43, 0.02), (0.2, 0.31), (-0.24, 0.29))], closed=True, color=colour, width=1.8, fill=tint(colour, k), layer=MARK)
    for x, at, words in ((1.2, 1.55, "copper"), (3.6, 3.7, "graphite"), (6.55, 6.55, "wall"), (9.2, 9.1, "oxide"), (12.25, 11.95, "aluminium")):
        c.segment((x, y1 - 0.1), (at, y1 + 0.75), width=0.5, color="muted", layer=MARK)
        c.text((at, y1 + 0.75), STRUT + words, pos="above", gap=1)
    c.segment((5.75, y0 + 0.15), (5.0, y0 - 0.65), width=0.5, color="muted", layer=MARK)
    c.text((5.0, y0 - 0.65), STRUT + "liquid with ions in all gaps", pos="below", gap=1)
    c.segment((12.0, y0 - 0.3), (11.4, y0 - 0.65), width=0.5, color="muted", layer=MARK)
    c.text((11.4, y0 - 0.65), STRUT + "case", pos="below", gap=1)
