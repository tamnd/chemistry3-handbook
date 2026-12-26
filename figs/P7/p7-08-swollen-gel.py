"""P7, Chapter 8, fig:wal-swollen-gel. One gel in strong and in weak salt water."""

from _p7 import STRUT, WATER, liquid, page, vessel
from _p7_08 import FAT, MARK, donnan, fixed

from chb.figlib import FULL, figure

EXTRA = [round(sum(donnan(-0.1, s)[1:]) - 2 * s, 3) for s in (0.1, 0.01)]
assert EXTRA == [0.024, 0.082]


@figure("p7-08-swollen-gel", size=(FULL, 2.7), kind="drawing",
        alt="Two glasses. Left, in strong salt water, a small gel with its threads close together. Right, in weak salt water, the same gel is much larger, its "
            "threads are far apart, and four arrows show water going in.")
def swollen(c):
    page(c, FULL, 2.7)
    for x, half, salt, more in ((3.4, 0.85, "0.1 mol/L", EXTRA[0]), (10.0, 1.65, "0.01 mol/L", EXTRA[1])):
        liquid(c, x - 2.5, 1.75, x + 2.5, 5.75)
        vessel(c, x - 2.5, 1.75, x + 2.5, 6.4)
        y = 3.7
        c.rounded_rect(x - half, y - half, x + half, y + half, 0.25, color="muted", width=1.0, fill="black!4")
        for k in (-0.55, 0.0, 0.55):
            pts = [(x + half * u, y + half * (k + 0.12 * (-1) ** j)) for j, u in enumerate((-0.95, -0.5, 0.0, 0.5, 0.95))]
            c.path(pts, color=FAT, width=2.0, smooth=True)
            for j in (1, 3):
                fixed(c, *pts[j], 0.13)
        if half > 1:
            for dx, dy in ((1, 0), (-1, 0)):
                c.arrow((x + 2.42 * dx, y + 2.4 * dy), (x + 1.35 * dx, y + 1.35 * dy), color=WATER, width=2.0, layer=MARK)
            c.arrow((x, 5.68), (x, 4.95), color=WATER, width=2.0, layer=MARK)
            c.arrow((x, 1.8), (x, 2.5), color=WATER, width=2.0, layer=MARK)
        c.text((x, 1.2), STRUT + "salt outside: " + salt)
        c.text((x, 0.6), STRUT + f"gel stronger by {more} mol/L", color="mutedtext")
    c.text((6.7, 4.3), STRUT + "same", color="mutedtext")
    c.text((6.7, 3.8), STRUT + "gel", color="mutedtext")
