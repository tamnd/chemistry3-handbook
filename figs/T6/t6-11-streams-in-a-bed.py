"""T6, Chapter 11, section 2. Ways through the gaps, and the stream along the wall."""

# names
import math

from _t6 import A, LINE, STEEL, TANK, mol, page, says, soft, tint, words
from _t6_11 import grain, top

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-11-streams-in-a-bed", size=(FULL, H), kind="particles",
        alt="On the left grains between two walls. Six molecules start at the bottom in one line. Three wind through the middle and are at different heights after the same time. One at each wall has gone much further, because the gaps are wider there. On the right a row of small cups, one for each gap: each is stirred and hands on to the next.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.0, 6.6, 1.35, 6.5
    c.segment((x0, y0), (x0, y1 + 0.3), color=STEEL, width=2.6)
    c.segment((x1, y0), (x1, y1 + 0.3), color=STEEL, width=2.6)
    r = 0.31
    for k in range(8):
        for i in range(6 + k % 2):
            x = x0 + 0.62 + (i + (0 if k % 2 else 0.5)) * 0.73
            if x < x1 - 0.55:
                grain(c, x, y0 + 0.35 + 0.64 * k, r - 0.04)
    for x, top, sway in ((x0 + 0.13, 6.3, 0.03), (x1 - 0.13, 6.45, 0.03)):
        c.path([(x + sway * math.sin(4 * (y0 + (top - y0) * i / 40)), y0 + (top - y0) * i / 40) for i in range(41)], color=A, width=1.4)
        mol(c, x, top, "A", 0.11)
    for start, stop in ((1, 4), (3, 3), (5, 5)):
        pts = [(x0 + 0.62 + start * 0.73, y0 - 0.1)]
        side = 1
        for k in range(stop + 1):
            row = y0 + 0.35 + 0.64 * k
            gap = 0.0 if k % 2 == 0 else 0.365 * side
            side = -side if k % 2 else side
            pts += [(x0 + 0.62 + start * 0.73 + gap, row - 0.13), (x0 + 0.62 + start * 0.73 + gap, row + 0.13)]
        c.path(soft(pts, times=2), color=A, width=1.4)
        mol(c, *pts[-1], "A", 0.11)
    words(c, 3.8, 0.75, "Two run along the walls.")
    for k in range(5):
        y = 1.5 + 1.0 * k
        c.path([(9.3, y + 0.62), (9.3, y + 0.1), (9.42, y), (10.68, y), (10.8, y + 0.1), (10.8, y + 0.62)], color=TANK, width=1.6, fill=tint(TANK, 0.8))
        c.path([(9.75 + 0.3 * math.cos(a), y + 0.32 + 0.13 * math.sin(a)) for a in [0.3 + 5.2 * i / 20 for i in range(21)]], color=LINE, width=1.0, arrow="->")
        if k < 4:
            c.arrow((10.45, y + 0.35), (10.45, y + 1.2), color=A, width=1.4)
    words(c, 10.05, 6.75, "each gap is a cup")
    words(c, 10.05, 0.75, "One grain further, one cup more.")
    says(c, 13.35, 0.2, "drawn, not to scale")
