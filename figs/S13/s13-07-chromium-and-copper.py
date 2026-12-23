"""S13, Chapter 7, fig:roo-chromium-and-copper. The two of the first 36 atoms where the order and the measurement differ."""

from _s13 import page

from chb.figlib import FULL, boxes, figure

ROWS = (("Cr", "[Ar] 3d4 4s2", "chromium, by the order", 0), ("Cr", "[Ar] 3d5 4s1", "chromium, measured", 5), ("Cu", "[Ar] 3d9 4s2", "copper, by the order", 0),
        ("Cu", "[Ar] 3d10 4s1", "copper, measured", 10))


@figure("s13-07-chromium-and-copper", size=(FULL, 2.35), kind="orbital",
        alt="Boxes of 3d and 4s in four rows. Chromium by the order has four arrows in 3d and two in 4s, and measured five and one. Copper by the "
            "order has nine in 3d and two in 4s, and measured ten and one. The arrow that stands in another place is marked.")
def two(c):
    page(c, FULL, 2.35)
    for k, (s, config, words, new) in enumerate(ROWS):
        y = 5.05 - 1.2 * k - 0.35 * (k > 1)
        b = boxes.draw(c, config, of=s, at=(5.2, y), mark={"3d": (new,)} if new else None)
        c.text((0.4, y + boxes.SIDE / 2), words, pos="right")
        if new:
            c.label((b.right + 0.4, y + boxes.SIDE / 2), rf"3\mathrm{{d}}^{{{new}}}4\mathrm{{s}}^{{1}}", pos="right")
