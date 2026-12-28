"""E3, Chapter 3: water takes an acid off a fat, and a drop of water in hot oil. For seeing only."""

from _e3_03 import (BACKBONE, BENT, FAT, FAT_LIGHT, FULL, GREY, HOT, INK, STRAIGHT, WATER, bubble, drop, figure, np, page, rect, tint, words)


def fat(c, x, y, chains, long=1.7, step=0.55):
    """A fat with its glycerol part upright on the left and three places. chains: colours, or None for a free OH group."""
    c.segment((x, y - step - 0.12), (x, y + step + 0.12), color=BACKBONE, width=3.4)
    for k, ink in enumerate(chains):
        v = y + step * (1 - k)
        if ink is None:
            words(c, x + 0.12, v, "OH", "right", WATER)
        else:
            c.segment((x, v), (x + long, v), color=ink, width=2.6)


@figure("e3-03-oil-splits-in-water", size=(FULL, 2.3), kind="mechanism",
        alt="A fat molecule drawn as an upright bar with three long chains, plus a water molecule. An arrow leads to the same bar with only two chains and an OH group, plus one free chain with the letters COOH at its end.")
def splits(c):
    page(c, FULL, 2.3)
    y = 3.1
    fat(c, 0.4, y, (STRAIGHT, BENT, STRAIGHT))
    words(c, 1.25, 1.35, "a fat")
    words(c, 2.75, y, "+")
    drop(c, 3.6, y, 0.3)
    words(c, 3.6, 1.35, "water", color=WATER)
    c.arrow((4.4, y), (6.1, y), color=HOT, width=1.8)
    words(c, 5.25, y + 0.5, "hot", color=HOT)
    fat(c, 6.7, y, (STRAIGHT, BENT, None))
    words(c, 7.55, 1.35, "a fat with two acids")
    words(c, 9.25, y, "+")
    words(c, 9.75, y, "HOOC", "right", HOT)
    c.segment((10.95, y), (12.9, y), color=STRAIGHT, width=2.6)
    words(c, 11.3, 1.35, "a free fatty acid", color=HOT)


@figure("e3-03-water-in-hot-oil", size=(FULL, 3.1), kind="drawing",
        alt="Three cuts through a pan of hot oil. In the first a blue drop of water sinks below the surface of the oil. In the second the drop has become a large bubble of steam inside the oil. In the third the bubble breaks through and throws drops of oil out of the pan.")
def water(c):
    page(c, FULL, 3.1)
    for k, said in enumerate(("water sinks in oil", "it boils under the oil", "steam throws oil out")):
        x = 0.25 + 4.45 * k
        c.path([(x, 4.0), (x, 1.3), (x + 4.0, 1.3), (x + 4.0, 4.0)], color=INK, width=2.6)
        if k < 2:
            rect(c, x + 0.05, 1.38, x + 3.95, 3.05 + 0.25 * k, FAT_LIGHT, None)
        else:
            c.polygon([(x + 0.05, 1.38), (x + 3.95, 1.38), (x + 3.95, 3.35), (x + 2.95, 3.2), (x + 2.6, 2.2), (x + 2.0, 1.75), (x + 1.4, 2.2), (x + 1.05, 3.2), (x + 0.05, 3.35)], fill=FAT_LIGHT, color=None)
        if k == 0:
            drop(c, x + 2.0, 1.95, 0.24)
            c.arrow((x + 2.0, 4.4), (x + 2.0, 2.45), color=WATER, width=1.1, dash="dashed")
        if k == 1:
            c.circle((x + 2.0, 2.25), 0.72, color=GREY, fill="white", width=1.4)
            words(c, x + 2.0, 2.25, "steam", color=GREY)
        if k == 2:
            words(c, x + 2.0, 2.75, "steam", color=GREY)
            for a, d in ((150, 2.3), (128, 2.9), (108, 2.5), (88, 3.1), (68, 2.5), (48, 2.9), (30, 2.3)):
                p = np.array([x + 2.0, 3.0]) + d * np.array([0.92 * np.cos(np.radians(a)), np.sin(np.radians(a))])
                drop(c, p[0], min(p[1], 6.6), 0.17, FAT, FAT_LIGHT)
        words(c, x + 2.0, 0.6, said, color=HOT if k == 2 else INK)
    words(c, 4.7, 7.2, "never water on burning fat", color=HOT)
