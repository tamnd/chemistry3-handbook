"""T3, Chapter 9, fig:dlt-three-views. The three gates in three views: what you meet, what the particles do, how we draw it."""

from _t3 import GREY, WATER, arrow, cross, dotted_box, page, tint, words
from _t3_09 import CHAIN, SMALL, bead, chain, wall_with_gates
from chb.figlib import FULL, figure


@figure("t3-09-three-views-uptake", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. Left, three everyday things stacked: a glass, a hand, a lung, the ways a molecule reaches and enters a "
            "person. Middle, a wall with a gap: a single small dot passes through, a short string of joined dots does not. Right, "
            "three boxes in a row joined by arrows, labelled reach, uptake and act, each box with a small cross that can strike it "
            "out.")
def views(c):
    page(c, FULL, 2.7)
    # ---- left: what you meet
    gx = 2.2
    c.polygon([(gx - 0.5, 4.9), (gx + 0.5, 4.9), (gx + 0.38, 6.1), (gx - 0.38, 6.1)], fill=tint(WATER, 0.6), color=WATER, width=1.0)
    c.circle((gx, 3.4), 0.4, fill=None, color="ink", width=1.2)          # a hand as a simple ring with fingers
    for a in range(5):
        c.segment((gx + 0.4 - 0.2 * a, 3.78), (gx + 0.5 - 0.2 * a, 4.15), color="ink", width=1.0)
    c.path([(gx - 0.45, 1.3), (gx - 0.45, 2.1), (gx, 2.4), (gx + 0.45, 2.1), (gx + 0.45, 1.3)], color="ink", width=1.1, smooth=True)
    words(c, gx, 0.5, "what you meet")
    # ---- middle: what the particles do
    mx = 6.7
    wall_with_gates(c, mx, 6.3, 1.1, [3.7], width=0.4, gap=0.7)
    bead(c, mx - 1.2, 3.7)
    arrow(c, [(mx - 0.9, 3.7), (mx + 0.9, 3.7)], colour=SMALL, width=1.0)
    bead(c, mx + 1.2, 3.7)
    chain(c, mx - 1.5, 5.2, n=4, step=0.34, colour=CHAIN, angle=0.0)
    cross(c, mx, 5.2, r=0.14)
    words(c, mx, 0.5, "what the particles do")
    # ---- right: how we draw it
    rx = 11.0
    labels = ["reach", "uptake", "act"]
    for i, t in enumerate(labels):
        y = 5.7 - 1.7 * i
        c.rounded_rect(rx - 1.0, y - 0.5, rx + 1.0, y + 0.5, 0.12, color="ink", width=1.0, fill=tint(GREY, 0.92))
        dotted_box(c, rx - 1.15, y - 0.65, rx + 1.15, y + 0.65)
        words(c, rx, y, t)
        cross(c, rx + 0.78, y + 0.28, r=0.12)
        if i < 2:
            arrow(c, [(rx, y - 0.65), (rx, y - 1.05)])
    words(c, rx, 0.5, "how we draw it")
