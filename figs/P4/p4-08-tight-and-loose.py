"""P4, Chapter 8, fig:pas-tight-and-loose. Two passes of the same height: a gap in the rock and a wide meadow."""

from _p4_08 import FILL, FULL, INK, PASS, SMALL, WAY, land, page, text, tint, walker

from chb.figlib import figure

H, TOP = 2.6, 2.9


def ridge(c, x0, x1, gap, words, many, name):
    m = (x0 + x1) / 2
    g = gap / 2
    pts = [(x0, 4.4), (x0 + 0.7, 5.2), (x0 + 1.2, 4.75), (m - g - 0.35, 4.3), (m - g - 0.1, 3.4), (m - g, TOP), (m + g, TOP), (m + g + 0.1, 3.4), (m + g + 0.35, 4.3),
           (x1 - 1.2, 4.9), (x1 - 0.6, 5.3), (x1, 4.5)]
    if gap > 2:
        pts = [(x0, 4.4), (x0 + 0.5, 5.2), (x0 + 0.9, 4.5), (m - g - 0.2, 3.5), (m - g, TOP), (m + g, TOP), (m + g + 0.2, 3.5), (x1 - 0.8, 4.6), (x1 - 0.4, 5.3), (x1, 4.5)]
    land(c, pts, 0.95)
    c.path([(m - g * 0.8, 1.05), (m + g * 0.8, 1.05), (m + g * 0.8, 1.95), (m + g * 0.8 + 0.22, 1.95), (m, 2.65), (m - g * 0.8 - 0.22, 1.95), (m - g * 0.8, 1.95)],
           closed=True, color=WAY, fill=tint(WAY, 0.45), width=1.0, layer=FILL)
    for i in range(many):
        walker(c, m + (i - (many - 1) / 2) * 0.55, TOP, 0.75, PASS)
    text(c, m, 6.05, words)
    text(c, m, 0.55, name, INK, "center", size=SMALL)


@figure("p4-08-tight-and-loose", size=(FULL, H), kind="drawing",
        alt="Two ridges seen from the valley, with a pass at the same height, marked by a dashed line. Left, a gap in the rock as wide as one walker, with a thin arrow. Right, a wide meadow with six "
            "walkers side by side and a wide arrow.")
def tight(c):
    page(c, FULL, H)
    ridge(c, 0.1, 6.0, 0.55, "tight", 1, "few arrangements at the top")
    ridge(c, 7.4, 13.3, 3.4, "loose", 6, "many arrangements at the top")
    c.segment((3.05, TOP), (10.4, TOP), color=PASS, width=0.8, dash="dashed")
    c.text((6.7, TOP), "same", pos="above", gap=3, size=SMALL, color=PASS)
    c.text((6.7, TOP), "height", pos="below", gap=3, size=SMALL, color=PASS)
