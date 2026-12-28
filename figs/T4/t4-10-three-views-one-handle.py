"""T4, Chapter 10, fig:ole-three-views-one-handle. Ethene in three views: the pipes, the double bond with its cloud, one line of symbols."""

from _t4_10 import FULL, GOOD, GREY, NEW, arrow, bead, figure, math, page, tint, words

H = 2.5


@figure("t4-10-three-views-one-handle", size=(FULL, H), kind="drawing",
        alt="Three panels. Left a rack with three pipes that end at a wall of a plant. Middle two carbon atoms with four hydrogen atoms and a cloud above and "
            "below the line between them. Right a double bond meets X, and a single bond with X at both ends comes out.")
def views(c):
    page(c, FULL, H)
    for k, name in enumerate(("in the plant", "in the molecule", "on paper")):
        x = 0.2 + 4.45 * k
        c.rounded_rect(x, 0.95, x + 4.15, 6.1, 0.12, color=GREY, width=0.8)
        words(c, x + 2.07, 0.5, name)
    # the pipes
    for y, d, ink in ((4.9, 0.26, GOOD), (4.05, 0.2, GREY), (3.35, 0.2, GREY)):
        c.polygon([(0.2, y - d), (4.35, y - d), (4.35, y + d), (0.2, y + d)], fill=tint(ink, 0.7), color="ink", width=0.9)
        for x in (1.35, 3.2):
            c.polygon([(x - 0.07, y - d - 0.12), (x + 0.07, y - d - 0.12), (x + 0.07, y + d + 0.12), (x - 0.07, y + d + 0.12)], fill=tint(ink, 0.45), color="ink", width=0.8)
    for x in (0.75, 2.27, 3.8):
        c.segment((x, 1.35), (x, 3.13), color="ink", width=1.8)
    c.segment((0.55, 3.08), (4.0, 3.08), color="ink", width=1.8)
    c.segment((0.2, 1.35), (4.35, 1.35), color="ink", width=1.0)
    words(c, 2.27, 5.62, "ethene", colour=GOOD)
    # the molecule with its cloud
    x, y = 6.72, 3.55
    for s in (-1, 1):
        c.polygon([(x + 1.0 * math.cos(t * math.pi / 30), y + s * (0.62 + 0.42 * math.sin(t * math.pi / 30))) for t in range(60)], fill=tint(GOOD, 0.72), color=GOOD, width=0.8)
    c.segment((x - 0.65, y), (x + 0.65, y), color="ink", width=2.2)
    for s in (-1, 1):
        for v in (-1, 1):
            c.segment((x + 0.65 * s, y), (x + 1.3 * s, y + 0.75 * v), color="ink", width=1.6)
            c.circle((x + 1.3 * s, y + 0.75 * v), 0.2, n=30, fill="#ffffff", color="ink", width=1.0)
        bead(c, x + 0.65 * s, y, 0.3, GREY)
    words(c, x, 5.3, "the open pair", colour=GOOD)
    # the line of symbols
    x = 11.17
    c.text((x, 5.0), r"$\mathrm{C{=}C}\;+\;\mathrm{X}$", pos="center")
    arrow(c, [(x, 4.6), (x, 3.75)], colour="ink", width=1.4)
    words(c, x + 0.2, 4.2, "catalyst", pos="right", colour=NEW)
    c.text((x, 2.75), r"$\mathrm{C{-}C}$", pos="center")
    for s in (-1, 1):
        c.segment((x + 0.36 * s, 2.5), (x + 0.15 * s, 1.95), color=NEW, width=1.2)
    c.text((x, 1.68), r"$\mathrm{X}$", pos="center", color=NEW)
