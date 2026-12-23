"""S14, Chapter 8, fig:met-lab-push-a-row. The push of the lab from above, with the larger coin in the line."""

import math

from _s14_08 import COIN, COPPER, MARK, NOTE, PUSH, STRUT, coin, page, ring

from chb.figlib import FULL, figure

D, BIG, EDGE_Y, EDGE_X, PLACE = 1.12, 1.12 * 1.2, 1.55, 12.9, 5     # coins, the larger coin, the tray, and the place of the larger coin from the left


def ruler(c, x0, y0, x1, y1, step=0.2):
    """A wooden ruler that lies along x, with short lines at its lower edge."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#F1DDB0", color="#8A6D1F", width=0.9)
    n = int((x1 - x0 - 0.2) / step)
    for k in range(n + 1):
        c.segment((x0 + 0.1 + k * step, y1), (x0 + 0.1 + k * step, y1 - (0.2 if k % 5 == 0 else 0.11)), color="#8A6D1F", width=0.5)


@figure("s14-08-lab-push-a-row", size=(FULL, 2.3), kind="apparatus",
        alt="A corner of a tray from above. Seven coins lie in a line at the edge, and the last one touches the corner on the right. The sixth coin is larger. Four coins lie in the hollows at the "
            "left end. One ruler lies along their far side, and the end of a second ruler pushes them to the right.")
def lab_push_a_row(c):
    page(c, FULL, 2.3)
    c.path([(0.3, EDGE_Y), (EDGE_X, EDGE_Y), (EDGE_X, 5.35)], color="ink", width=3.0)
    x, row = EDGE_X, []
    for j in range(6, -1, -1):
        r = BIG / 2 if j == PLACE else D / 2
        x = x - r if not row else row[-1][0] - math.sqrt((row[-1][2] + r) ** 2 - (row[-1][2] - r) ** 2)
        row.append((x, EDGE_Y + r, r))
    row = row[::-1]
    for j, (px, py, r) in enumerate(row):
        coin(c, (px, py), r, COPPER if j == PLACE else COIN, words=str(j + 1))
    ring(c, row[PLACE][:2], BIG / 2 + 0.05, NOTE)
    up = [((row[j][0] + row[j + 1][0]) / 2, EDGE_Y + D / 2 + D * math.sqrt(3) / 2) for j in range(4)]
    for p in up:
        coin(c, p, D / 2)
    top = up[0][1] + D / 2
    ruler(c, 3.6, top + 0.02, 12.2, top + 0.62)
    left = up[0][0] - D / 2
    ruler(c, 0.7, up[0][1] - 0.3, left - 0.02, up[0][1] + 0.3)
    c.arrow((0.9, up[0][1] - 0.62), (left - 0.6, up[0][1] - 0.62), color=PUSH, width=2.4)
    c.text((0.9, up[0][1] - 1.05), STRUT + "push slowly", pos="right", gap=0, color=PUSH)
    c.arrow((7.9, top + 0.72), (7.9, top + 1.25), color=MARK, width=1.4, both=True)
    c.text((8.15, top + 1.0), STRUT + "this ruler gives way", pos="right", gap=0, color=MARK)
    c.text((7.0, 1.0), STRUT + "edge of the tray")
    c.text((EDGE_X, 1.0), STRUT + "corner", pos="left", gap=0)
    c.text((7.0, 0.42), STRUT + "The coin at place 6 is larger.")
