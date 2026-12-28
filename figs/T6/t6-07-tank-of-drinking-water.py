"""T6, Chapter 7, section 6. The same basin from above, without walls and with walls."""

from _t6 import RIGHT, TANK, WRONG, page, rect, says, soft, tint, words
from _t6_07 import FULL, figure

H = 3.0


@figure("t6-07-tank-of-drinking-water", size=(FULL, H), kind="drawing",
        alt="Two basins seen from above. In the empty one the stream runs from the inlet on the left straight to the outlet on the right, and the water in the four corners stands. In the other one five walls, each open at one end, force the stream to go up and down six times.")
def way(c):
    page(c, FULL, H)
    for x0, title, col in ((0.8, "an empty basin", WRONG), (7.5, "a basin with walls", RIGHT)):
        x1, y0, y1 = x0 + 5.1, 1.6, 5.7
        rect(c, x0, y0, x1, y1, colour=None, width=0, fill=tint(TANK, 0.86))
        c.path([(x0, 3.95), (x0, y1), (x1, y1), (x1, 3.95)], color=TANK, width=2.6)
        c.path([(x0, 3.35), (x0, y0), (x1, y0), (x1, 3.35)], color=TANK, width=2.6)
        words(c, (x0 + x1) / 2, 6.3, title)
        if col == WRONG:
            for s in (-1, 0, 1):
                c.path(soft([(x0 - 0.5, 3.65 + 0.12 * s), (x0 + 1.2, 3.65 + 0.4 * s), (x1 - 1.2, 3.65 + 0.4 * s), (x1 + 0.55, 3.65 + 0.12 * s)]), color=col, width=1.8, arrow="->")
            for y in (2.2, 5.1):
                for x in (x0 + 0.9, x1 - 0.9):
                    words(c, x, y, "stands", colour="mutedtext")
            words(c, (x0 + x1) / 2, 1.05, "some water is out in a tenth of the time")
        else:
            pts = [(x0 - 0.5, 3.65)]
            for k in range(6):
                x = x0 + 0.425 + 0.85 * k
                a, b = (2.0, 5.3) if k % 2 == 0 else (5.3, 2.0)
                pts += [(x, 3.65 if k == 0 else a), (x, b if k < 5 else 3.65)] if k else [(x, 3.65), (x, 5.3)]
                if k:
                    w = x0 + 0.85 * k
                    c.segment((w, y0 if k % 2 else y0 + 0.75), (w, y1 - 0.75 if k % 2 else y1), color=TANK, width=2.0)
            pts.append((x1 + 0.55, 3.65))
            c.path(soft(pts, times=2), color=col, width=2.0, arrow="->")
            words(c, (x0 + x1) / 2, 1.05, "no water finds the short way")
    says(c, 13.3, 0.3, "drawn, not to scale")
