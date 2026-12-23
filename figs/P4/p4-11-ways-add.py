"""P4, Chapter 11, fig:hel-ways-add. One tank, a thin pipe that is always open, and a second pipe as wide as the helper makes it."""

from _p4_11 import FULL, NEW, OLD, UNDER, USED, lines, page, tint, way

from chb.figlib import figure


def tank(c, x, wide, words):
    w, foot, top = 2.6, 3.2, 5.7
    c.path([(x, foot), (x + w, foot), (x + w, top - 0.45), (x, top - 0.45)], closed=True, color=None, fill=tint(USED, 0.72), layer=UNDER)
    c.label((x + w / 2, 4.3), "\\mathrm{A}", pos="center")
    for px, r, colour in ((x + 0.6, 0.08, OLD), (x + 1.8, wide, NEW)):
        if r:
            c.polygon([(px - r, 1.7), (px + r, 1.7), (px + r, foot), (px - r, foot)], fill=tint(USED, 0.72), color=None, layer=UNDER)
            for s in (-1, 1):
                c.segment((px + s * r, foot), (px + s * r, 1.7), color=colour, width=1.5)
            way(c, (px, 1.6), (px, 1.05), color=colour, width=1.0 + 3 * r)
    cut = [(x, top), (x, foot), (x + 0.52, foot)], [(x + 0.68, foot), (x + 1.8 - wide, foot)], [(x + 1.8 + wide, foot), (x + w, foot), (x + w, top)]
    for part in cut:
        c.path(part, width=1.2)
    c.text((x + w / 2, 6.1), words, pos="center")


@figure("p4-11-ways-add", size=(FULL, 2.6), kind="drawing",
        alt="Three tanks filled with A. Each has a thin pipe on the left, always the same. The first tank has no second pipe: no helper. The second "
            "one has a second pipe that is as thin as the first: some helper. The third one has a wide second pipe: much helper.")
def pipes(c):
    page(c, FULL, 2.6)
    for x, wide, words in ((0.6, 0.0, "no helper"), (5.0, 0.08, "some helper"), (9.4, 0.42, "much helper")):
        tank(c, x, wide, words)
    c.label((1.2, 0.65), "k_0", pos="center", color=OLD)
    c.label((5.6, 0.65), "k_0", pos="center", color=OLD)
    c.label((6.9, 0.65), "k_\\mathrm{c}[\\mathrm{C}]", pos="center", color=NEW)
    c.label((10.0, 0.65), "k_0", pos="center", color=OLD)
    c.label((11.25, 0.65), "k_\\mathrm{c}[\\mathrm{C}]", pos="center", color=NEW)
    lines(c, 1.75, 2.6, "one way", pos="right", color="muted")
    lines(c, 7.35, 2.6, "the ways add", pos="right", color="muted")
