"""T2, Chapter 7, fig:hxr-shell-and-tubes. A bundle of tubes in a shell, cut open from the side."""

from _t2_07 import BACK, COLD, FULL, GREY, HEAT, MARK, STEEL, arrow, figure, page, rect, words


@figure("t2-07-shell-and-tubes", size=(FULL, 2.9), kind="apparatus",
        alt="A long shell cut open from the side. Five straight tubes run through it from a chamber on the left to a chamber on the right. The hot stream goes through the tubes to the "
            "right. The cold stream enters the shell at the lower right, winds up and down round four plates, and leaves at the upper left.")
def views(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 3.0, 10.7, 1.9, 5.5
    rect(c, x0, y0, x1, y1, colour=None, fill=COLD, k=0.86, width=0, layer=BACK)
    rect(c, 1.7, y0, x0 - 0.2, y1, colour=None, fill=HEAT, k=0.8, width=0, layer=BACK)
    rect(c, x1 + 0.2, y0, 12.0, y1, colour=None, fill=HEAT, k=0.9, width=0, layer=BACK)
    for a in (x0 - 0.2, x1):
        rect(c, a, y0, a + 0.2, y1, colour=STEEL, fill=STEEL, k=0.3, width=0.6)
    c.path([(3.6, y1), (1.7, y1), (1.7, y0), (9.5, y0)], color=STEEL, width=2.4)
    c.path([(4.4, y1), (12.0, y1), (12.0, y0), (10.3, y0)], color=STEEL, width=2.4)
    for a, up in ((3.6, 1), (4.4, 1)):
        c.path([(a, y1), (a, y1 + 0.8)], color=STEEL, width=2.4)
    for a in (9.5, 10.3):
        c.path([(a, y0), (a, y0 - 0.8)], color=STEEL, width=2.4)
    for i in range(5):
        y = 2.3 + 0.7 * i
        rect(c, x0 - 0.2, y - 0.11, x1 + 0.2, y + 0.11, colour=STEEL, fill=HEAT, k=0.82, width=0.7, layer=MARK)
    for i, a in enumerate((4.9, 6.1, 7.3, 8.5)):
        low, high = (y0, 4.75) if i % 2 else (2.65, y1)
        rect(c, a - 0.05, low, a + 0.05, high, colour=STEEL, fill=STEEL, k=0.1, width=0.5, layer=MARK)
    way = [(9.9, 1.0), (9.9, 2.6), (9.3, 4.9), (8.5, 5.15), (7.9, 4.6), (7.75, 2.8), (7.3, 2.25), (6.75, 2.8), (6.6, 4.6), (6.1, 5.15), (5.55, 4.6), (5.4, 2.8), (4.9, 2.25),
           (4.3, 2.8), (4.0, 4.6), (4.0, 6.2)]
    c.path(way, color=COLD, width=2.6, smooth=True, layer=MARK)
    arrow(c, (4.0, 5.9), (4.0, 6.7), COLD, 2.6)
    arrow(c, (9.9, 0.6), (9.9, 1.3), COLD, 2.6)
    arrow(c, (0.9, 3.7), (1.9, 3.7), HEAT, 2.6)
    arrow(c, (11.7, 3.7), (12.8, 3.7), HEAT, 2.6)
    words(c, 0.95, 4.2, "hot in", colour=HEAT)
    words(c, 12.8, 4.2, "hot out", colour=HEAT)
    words(c, 4.7, 6.5, "cold stream out", pos="right", colour=COLD)
    words(c, 9.2, 0.75, "cold stream in", pos="left", colour=COLD)
    words(c, 9.0, 6.5, "plates send it to and fro", colour="mutedtext")
    c.segment((8.5, 6.25), (7.3, 5.3), color=GREY, width=0.6)
    words(c, 3.2, 1.2, "chamber, then the tubes", colour="mutedtext")
