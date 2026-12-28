"""P8, Chapter 9: a jelly, rods side by side, and one number on a line."""

from _p8_09 import BACK, EDGE, FULL, GLASS, HEAD, OIL, bead, figure, math, page, panel, polar, pool, tint, turn, words


@figure("p8-09-three-views-shapes", size=(FULL, 2.75), kind="three-views",
        alt="Three panels. You see: a tilted glass with a jelly that does not run to the lower side. The particles: the ends of many rods of "
            "soap side by side in a honeycomb, with water between them. The signs: a line for the packing number p from 0 to 1, with "
            "ball up to a third, rod up to a half and sheet up to one, and a mark at 0.42 among the rods.")
def three(c):
    page(c, FULL, 2.75)
    for k, t in enumerate(("You see", "The particles", "The signs")):
        panel(c, 0.15 + 4.45 * k, 0.75, 4.4 + 4.45 * k, 6.75, t)
    o, a = (2.5, 1.55), 20
    c.path([turn(o, a, -0.95, 0.03), turn(o, a, 0.95, 0.03), turn(o, a, 0.95, 2.1), turn(o, a, 0.3, 2.0), turn(o, a, -0.95, 1.8)], closed=True, color=EDGE,
           width=0.8, fill=tint(OIL, 0.66), layer=BACK)
    c.path([turn(o, a, -1, 3.4), turn(o, a, -1, 0), turn(o, a, 1, 0), turn(o, a, 1, 3.4)], color=GLASS, width=2.0)
    for u, v, r in ((-0.4, 0.7, 0.09), (0.35, 1.2, 0.13), (0.1, 0.4, 0.07), (-0.3, 1.45, 0.08)):
        c.circle(turn(o, a, u, v), r, color=EDGE, width=0.7, fill="white")
    words(c, 2.28, 0.35, "a jelly with bubbles that stay")
    pool(c, 4.72, 0.87, 8.73, 6.1, skin=False, light=0.86)
    for j in range(6):
        for i in range(5 if j % 2 else 4):
            bead(c, (6.725 + 0.84 * (i - (2 if j % 2 else 1.5)), 3.48 + 0.84 * math.sqrt(3) / 2 * (j - 2.5)), 0.31)
    words(c, 6.72, 0.35, "rods, seen from their ends")
    x0, w, y = 9.4, 3.4, 3.1
    c.path([(x0, y), (x0 + w + 0.25, y)], arrow="->", width=1.2)
    for v, t in ((0, "0"), (1 / 3, "1/3"), (1 / 2, "1/2"), (1, "1")):
        c.segment((x0 + w * v, y - 0.1), (x0 + w * v, y + 0.1), width=1.0)
        words(c, x0 + w * v + (0.1 if v == 1 / 2 else -0.08 if v == 1 / 3 else 0), y - 0.42, t)
    for u, v, t in ((0, 1 / 3, "ball"), (1 / 3, 1 / 2, "rod"), (1 / 2, 1, "sheet")):
        c.path([(x0 + w * u + 0.03, y + 0.35), (x0 + w * v - 0.03, y + 0.35)], color=HEAD, width=3.5)
        words(c, x0 + w * (u + v) / 2, y + 0.75, t)
    c.polygon([(x0 + 0.42 * w, y + 0.03), polar((x0 + 0.42 * w, y), 250, 0.3), polar((x0 + 0.42 * w, y), 290, 0.3)], fill="ink", color="ink", width=0.5)
    words(c, 11.1, 5.2, r"$p = \dfrac{v}{a\,l}$")
    words(c, 11.1, 1.75, r"$p = 0.42$")
    words(c, 11.15, 0.35, "one number decides")
