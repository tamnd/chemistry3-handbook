"""E1, Chapter 10, fig:glu-why-white-hides. Light in a clear film and in a film with grains of titanium dioxide."""

from _e1_10 import CHAIN, box, page, polar, tint, words

from chb.figlib import FILL, FULL, figure

LIGHT = "#B45309"
GRAINS = [(0.55, 0.55), (1.2, 1.5), (1.45, 0.35), (2.0, 1.0), (2.55, 1.7), (2.75, 0.45), (3.3, 1.15), (3.85, 0.3), (4.0, 1.75), (4.6, 0.95), (5.1, 1.6), (5.35, 0.4),
          (0.45, 1.75), (5.75, 1.2)]
WAYS = [((0.75, 4.0), (1.2, 1.5), (2.0, 1.0), (2.55, 1.7), (2.15, 3.9)), ((2.7, 4.0), (3.3, 1.15), (2.75, 0.45), (2.0, 1.0), (1.2, 1.5), (0.35, 3.3)),
        ((4.35, 4.0), (4.6, 0.95), (3.85, 0.3), (3.3, 1.15), (4.0, 1.75), (3.55, 3.9)), ((5.55, 4.0), (5.1, 1.6), (4.6, 0.95), (5.35, 0.4), (5.75, 1.2), (6.0, 3.6))]


@figure("e1-10-why-white-hides", size=(FULL, 2.55), kind="drawing",
        alt="Two films on a dark wall, cut through, with light that comes from above. In the clear film four rays go straight through and end at the dark wall. In the film with white grains "
            "four rays go from grain to grain, and each of them leaves the film at the top again.")
def white(c):
    page(c, FULL, 2.55)
    y = 1.6
    for x, grains, name in ((0.15, False, "a clear film: you see the wall"), (7.05, True, "a film with grains: you see white")):
        box(c, x, y - 0.6, x + 6.3, y, fill="#3F3F46", color="ink")
        box(c, x, y, x + 6.3, y + 2.05, fill=tint(CHAIN, 0.85), color=CHAIN, width=0.9)
        words(c, x + 3.15, 0.5, name)
        if grains:
            for k, (a, b) in enumerate(GRAINS):
                p = (x + a, y + b)
                c.path([polar(p, 50 * j + 17 * k, 0.17 + 0.05 * ((j + k) % 2)) for j in range(7)], closed=True, color="ink", width=0.8, fill="white", layer=FILL)
            for way in WAYS:
                pts = [(x + a, y + b) for a, b in way]
                c.path(pts[:-1], color=LIGHT, width=1.2)
                c.arrow(pts[-2], pts[-1], color=LIGHT, width=1.2)
        else:
            for a in (0.75, 2.2, 3.65, 5.1):
                c.path([(x + a, y + 4.0), (x + a + 0.35, y + 2.05)], color=LIGHT, width=1.2)
                c.arrow((x + a + 0.35, y + 2.05), (x + a + 0.6, y), color=LIGHT, width=1.2)
