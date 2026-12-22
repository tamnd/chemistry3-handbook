"""F2, Chapter 3, fig:eha-paper-strip. A strip of tissue on the lower edge of the sash, and its three answers."""

from _f2_03 import AIR, GLASS, GOOD, LIQUID, STEEL, spline

from chb.figlib import WIDE, figure, tint


@figure("f2-03-paper-strip", size=(WIDE, 1.9), kind="drawing",
        alt="Three times the front of a hood from the side: a sash with a strip of paper at its lower edge, and the floor of the hood. The room is on the left. (a) The strip leans "
            "to the right, into the hood, and the arrow of the air points the same way. (b) The strip hangs straight down and there is no arrow. (c) The strip leans to the "
            "left, into the room, and the arrow points into the room.")
def strip(c):
    c.view(0, 10.7, 0, 4.8)
    for i, side in enumerate((1, 0, -1)):
        x = 1.35 + 3.6 * i
        c.polygon([(x, 0.4), (x + 1.95, 0.4), (x + 1.95, 4.0), (x, 4.0)], fill=tint(AIR, 0.93), color=None)
        c.polygon([(x - 0.1, 0.12), (x + 1.95, 0.12), (x + 1.95, 0.4), (x, 0.4), (x - 0.1, 0.3)], fill=tint(STEEL, 0.45), width=0.8)
        c.segment((x, 3.3), (x, 4.0), width=1.4)
        c.segment((x + 0.1, 2.45), (x + 0.1, 4.0), color=GLASS, width=2.8)
        c.segment((x - 0.06, 2.45), (x + 0.24, 2.45), width=2.0)
        pts = [(x + 0.1, 2.42), (x + 0.1 + 0.18 * side, 2.0), (x + 0.1 + 0.55 * side, 1.62), (x + 0.1 + 1.0 * side, 1.42)] if side else [(x + 0.1, 2.42), (x + 0.12, 1.9), (x + 0.08, 1.2)]
        c.path(spline(pts, 8), color=GOOD if side > 0 else LIQUID, width=3.2)
        if side:
            a, b = (x - 0.75, x + 1.5) if side > 0 else (x + 1.5, x - 0.75)
            c.segment((a, 0.9), (b, 0.9), color=AIR if side > 0 else LIQUID, width=1.2, arrow="->")
        c.text((x - 1.0, 4.45), f"({'abc'[i]})  " + ("leans in", "hangs", "leans out")[i], pos="right", gap=0)
    c.text((0.05, 3.2), "room", pos="right", gap=0, color="muted")
    c.text((1.7, 3.2), "hood", pos="right", gap=0, color="muted")
