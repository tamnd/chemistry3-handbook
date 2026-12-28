"""M3, Chapter 6, fig:jnc-backwards. One junction as a lamp and as a solar cell, with the bands and the wire."""

from _m3_06 import ELECTRON, FULL, HOLE, bands, dot, figure, page, say, visible, wave

COLOURS = "real"


@figure("m3-06-the-same-backwards", size=(FULL, 3.2), kind="graph",
        alt="Two pairs of bands with the n-type side on the left. Left, a lamp: the step is small, an electron and an electron hole come from both sides, meet in the middle, and a wavy arrow goes "
            "out. Right, a solar cell: the step is high, a wavy arrow comes in and makes a pair, and the electron goes down to the left, the electron hole up to the right.")
def twice(c):
    page(c, FULL, 3.2)
    blue = visible(467)
    c.segment((6.65, 0.4), (6.65, 7.7), color="muted", width=0.7)
    # the lamp
    x0, x1, y, gap = 0.6, 6.0, 2.1, 2.4
    edge = bands(c, x0, x1, y, gap, 0.35, 0.6, depth=0.65)
    mid = (x0 + x1) / 2
    for i in range(4):
        dot(c, x0 + 0.3 + 0.36 * i, y + gap + 0.18, r=0.11)
        dot(c, x1 - 0.3 - 0.36 * i, y + 0.35 - 0.18, HOLE, r=0.11)
    c.path([(x0 + 1.65, y + gap + 0.3), (mid - 0.2, edge(mid - 0.2) + 0.3)], color=ELECTRON, width=1.3, arrow="->")
    c.path([(x1 - 1.65, y + 0.05), (mid + 0.25, y - 0.05)], color=HOLE, width=1.3, arrow="->")
    dot(c, mid, edge(mid) + 0.18, r=0.12)
    dot(c, mid, edge(mid) - gap - 0.18, HOLE, r=0.12)
    c.path([(mid, edge(mid)), (mid, edge(mid) - gap + 0.02)], color=ELECTRON, width=1.3, arrow="->")
    wave(c, (mid + 0.2, y + 1.35), (x1, y + 1.35), blue, n=4)
    say(c, 3.3, 7.35, "lamp: current in, light out")
    # the solar cell
    x0, x1, gap, up = 7.3, 12.7, 1.6, 1.7
    edge = bands(c, x0, x1, y, gap, up, 1.2, depth=0.65)
    mid = (x0 + x1) / 2
    top, low = edge(mid + 0.1), edge(mid + 0.1) - gap
    dot(c, mid + 0.1, top + 0.18, r=0.12)
    dot(c, mid + 0.1, low - 0.18, HOLE, r=0.12)
    c.path([(mid + 0.1, low), (mid + 0.1, top - 0.02)], color=ELECTRON, width=1.3, arrow="->")
    c.path([(mid - 0.15, top + 0.18), (mid - 0.85, edge(mid - 0.85) + 0.3), (x0 + 0.5, y + gap + 0.3)], color=ELECTRON, width=1.3, arrow="->")
    c.path([(mid + 0.35, low - 0.18), (mid + 0.95, edge(mid + 0.95) - gap - 0.3), (x1 - 0.5, y + up - 0.3)], color=HOLE, width=1.3, arrow="->")
    wave(c, (x1 + 0.1, 4.75), (mid + 0.3, (top + low) / 2 + 0.1), blue, n=4)
    say(c, 10.0, 7.35, "solar cell: light in, current out")
    for a, b in ((0.6, 6.0), (7.3, 12.7)):
        say(c, a + 0.9, 0.95, "n-type")
        say(c, b - 0.9, 0.95, "p-type")
