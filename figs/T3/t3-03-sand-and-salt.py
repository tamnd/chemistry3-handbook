"""T3, Chapter 3, fig:cta-sand-and-salt. The home lab on one table."""

from _t3 import GONE, GREY, WATER, arrow, page, says, tint, words

from chb.figlib import figure

SAND = "#B08D57"


def jar(c, x, y, w, h, level, ink=WATER):
    """An open jar with its floor at y, and what is in it up to the height level."""
    if level:
        c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level), (x - w / 2, y + level)], fill=tint(ink, 0.75), color=None)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.2)


@figure("t3-03-sand-and-salt", size=(5.3, 3.2), kind="apparatus",
        alt="Three pictures from left to right. A jar with 100 grams of sand, 10 grams of salt and 100 grams of water. A second jar with a paper filter in its mouth: the wet sand lies in the paper and clear salt water drops into the jar. A wide flat dish with a thin layer of water, from which vapour leaves, and white crystals at the rim. Jars and dish have a label: lab, do not drink.")
def lab(c):
    page(c, 5.3, 3.2)
    y = 2.6
    jar(c, 2.1, y, 2.2, 3.0, 2.0)
    c.polygon([(1.0, y), (3.2, y), (3.2, y + 0.9), (1.0, y + 0.9)], fill=tint(SAND, 0.45), color=None)
    for i in range(38):
        c.circle((1.12 + (i * 0.337) % 1.98, y + 0.1 + (i * 0.213) % 0.72), 0.035, fill=SAND, color=SAND)
    c.path([(1.0, y + 3.0), (1.0, y), (3.2, y), (3.2, y + 3.0)], color="ink", width=1.2)
    x = 6.7
    jar(c, x, y, 2.2, 3.0, 0.8)
    c.polygon([(x - 0.95, y + 2.9), (x + 0.95, y + 2.9), (x + 0.12, y + 1.35), (x - 0.12, y + 1.35)], fill="white", color=GREY, width=1.0)
    c.polygon([(x - 0.6, y + 2.25), (x + 0.6, y + 2.25), (x + 0.12, y + 1.35), (x - 0.12, y + 1.35)], fill=tint(SAND, 0.45), color=SAND, width=0.7)
    c.path([(x - 0.95, y + 2.9), (x - 1.2, y + 3.05), (x - 1.25, y + 2.6)], color=GREY, width=1.0)
    c.path([(x + 0.95, y + 2.9), (x + 1.2, y + 3.05), (x + 1.25, y + 2.6)], color=GREY, width=1.0)
    for k in (1.12, 0.95):
        c.circle((x, y + k), 0.05, fill=WATER, color=WATER)
    x = 11.2
    c.polygon([(x - 1.5, y), (x + 1.5, y), (x + 1.55, y + 0.2), (x - 1.55, y + 0.2)], fill=tint(WATER, 0.75), color=None)
    c.path([(x - 1.65, y + 0.5), (x - 1.5, y), (x + 1.5, y), (x + 1.65, y + 0.5)], color="ink", width=1.2)
    for d in (-1.42, -1.2, -1.0, 1.0, 1.22, 1.42):
        c.polygon([(x + d - 0.08, y + 0.03), (x + d + 0.08, y + 0.03), (x + d + 0.08, y + 0.19), (x + d - 0.08, y + 0.19)], fill="white", color="ink", width=0.7)
    for d in (-0.7, 0.0, 0.7):
        arrow(c, [(x + d, y + 0.55), (x + d, y + 1.5)], "mass", colour=WATER)
    words(c, x, y + 1.85, "water leaves", colour=WATER)
    arrow(c, [(3.8, y + 1.3), (4.9, y + 1.3)])
    arrow(c, [(8.2, y + 1.3), (9.3, y + 1.3)])
    for px, py in ((2.1, y + 1.5), (6.7, y + 0.38)):
        c.rounded_rect(px - 0.95, py - 0.26, px + 0.95, py + 0.26, 0.05, color=GREY, width=0.6, fill="white")
        words(c, px, py, "do not drink", size="tiny")
    words(c, 11.2, y - 0.4, "label: do not drink", size="tiny")
    words(c, 2.1, 6.4, "stir")
    words(c, 6.7, 6.4, "let it drop")
    words(c, 11.2, 6.4, "wait some days")
    words(c, 2.1, 1.75, ["sand 100 g, salt 10 g,", "water 100 g"])
    words(c, 6.7, 1.75, ["the sand stays", "in the paper"], colour=GONE)
    words(c, 11.2, 1.55, "dry salt")
    says(c, 13.2, 0.4, "our plan; nobody has done it yet")
