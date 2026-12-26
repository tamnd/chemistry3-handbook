"""M1, Chapter 13, fig:hrd-small-guests. Chains of PVC without and with small molecules between them."""

import math

from _m1_13 import HOT, LOOSE, RIGHT, TWO, chain, dot, lines, molecules, page, panel, tint, words

from chb.figlib import FULL, figure


def row_of(c, x, y, n, gap, flip, dx=0.0):
    """A chain as a zigzag with a full mark, the polar place, at each second bend."""
    pts = [(x + gap * k, y + (0.13 if k % 2 else -0.13)) for k in range(n)]
    c.path(pts, color=LOOSE, width=1.5)
    for k, (p, q) in enumerate(pts):
        if (k % 4 == 1) if flip > 0 else (k % 4 == 0):
            c.segment((p, q), (p, q + 0.3 * flip), color=LOOSE, width=1.2)
            dot(c, (p, q + 0.34 * flip), "circle", RIGHT, r=0.1)


@figure("m1-13-small-guests", size=(FULL, 2.6), kind="particles",
        alt="Left: four chains close together. Green marks, the polar places, of neighbouring chains touch by dashed lines. Right: the chains stand farther apart, long oval molecules lie between them, and arrows "
            "show that pieces of the chains move.")
def guests(c):
    page(c, FULL, 2.6)
    panel(c, 0.15, 1.05, 6.35, 6.2, k=0.97)
    panel(c, 7.15, 1.05, 13.4, 6.2, k=0.97)
    for k, y in enumerate((1.75, 2.75, 4.35, 5.35)):
        row_of(c, 0.55, y, 21, 0.27, 1 if k % 2 == 0 else -1)
    for y in (2.25, 4.85):
        for k in range(5):
            c.segment((0.86 + 1.08 * k, y), (1.6 + 1.08 * k, y), color=RIGHT, width=0.9, dash="dotted")
    for k, y in enumerate((1.6, 3.25, 4.05, 5.7)):
        row_of(c, 7.55, y, 21, 0.27, 1 if k % 2 == 0 else -1)
    for y, xs in ((2.42, (8.1, 9.5, 10.9, 12.3)), (3.65, (8.2, 10.35, 12.5)), (4.88, (8.0, 9.4, 10.9, 12.4))):
        for x in xs:
            c.path([(x + 0.42 * math.cos(0.3 * j), y + 0.15 * math.sin(0.3 * j)) for j in range(21)], color=TWO, width=1.1, closed=True, fill=tint(TWO, 0.6))
    for x, y, s in ((9.27, 3.65, 1), (11.42, 3.65, -1)):
        c.arrow((x - 0.4 * s, y), (x + 0.4 * s, y), color=HOT, width=1.4)
    words(c, 3.25, 0.5, "hard, as in a pipe")
    words(c, 10.25, 0.5, "soft, as in a raincoat")
