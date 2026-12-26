"""P6, Chapter 12, fig:ups-opening. A folded thread between two beads, and three pieces of work."""

from _p6_12 import ENERGY, FILL, FULL, GREY, MARK, SMALL, STORE, WAY, arrow, page, pairs, pearl, rect, words

from chb.figlib import figure


@figure("p6-12-opening-thread-between-beads", size=(FULL, 3.2), kind="apparatus",
        alt="Left: a folded thread like a zip, tied by two long handles to two beads. One bead is held, the other one is pulled to "
        "the right. Right: three bars for the work of three openings, 114, 117 and 111 kT, invented, and a dashed line at 110.3.")
def f(c):
    page(c, FULL, 3.2)
    a, b = pairs(c, 3.9, 3.2, 12, 4)
    pearl(c, 0.95, 2.55)
    pearl(c, 6.85, 2.55)
    for p, q in ((a, (1.50, 2.6)), (b, (6.30, 2.6))):
        c.path([p, q], color=STORE, width=3.4)
        c.path([p, q], color="white", width=1.2)
    arrow(c, (7.0, 1.75), (8.1, 1.75), width=2.0)
    words(c, 7.0, 1.3, "pulled", pos="right")
    words(c, 0.4, 1.3, "held", pos="right")
    words(c, 4.75, 5.3, "folded thread", pos="right", color=WAY)
    words(c, 2.75, 1.95, "handle", color=STORE)
    arrow(c, (2.75, 2.2), (2.6, 2.72), color=STORE, width=0.8)
    x0, k = 9.6, 0.42
    for i, w in enumerate((114, 117, 111)):
        x, top = x0 + 1.15 * i, 1.6 + k * (w - 106)
        rect(c, x, 1.6, x + 0.75, top, color=ENERGY, fill=ENERGY, k=0.7, layer=FILL)
        words(c, x + 0.37, top + 0.27, f"{w}", color=ENERGY)
        words(c, x + 0.37, 1.25, f"{i + 1}", size=SMALL)
        c.path([(x - 0.1, 1.78), (x + 0.25, 1.9), (x + 0.5, 1.78), (x + 0.85, 1.9)], color="white", width=3.0, layer=MARK)
    y = 1.6 + k * 4.3
    c.segment((x0 - 0.2, y), (x0 + 3.3, y), dash="dashed", width=1.2, layer=MARK)
    words(c, x0 - 0.3, y, "110.3", pos="left", size=SMALL)
    c.segment((x0 - 0.2, 1.6), (x0 + 3.3, 1.6), width=0.9)
    words(c, x0 - 0.2, 7.0, "work in $kT$", pos="right")
    words(c, x0 + 1.5, 0.75, "opening; invented numbers", size=SMALL, color=GREY)
