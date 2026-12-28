"""B2, Chapter 11, fig:mtc-parts. The parts of ATP synthase and what turns."""

from _b2_11 import BODY, STAND, TURN, page, rect, round_arrow, say, tint, wall, wheel
from chb.figlib import FULL, figure

H = 3.55


@figure("b2-11-parts-of-the-wheel", size=(FULL, H), kind="apparatus",
        alt="A wall runs from left to right, outside above and inside below. In it stands a barrel of upright staves, the ring, in strong green. "
            "From it a crooked green shaft hangs down between two pale halves of the head. A pale block beside the ring, the holder, goes on as an "
            "arm beside the shaft and grips the head from below. A bar at the left says 21 nanometres for the whole.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 13.35, 6.35, 7.55)
    wheel(c, 5.9, 6.95, 1.55)
    say(c, 0.35, 8.55, r"\textbf{outside}", "right")
    say(c, 0.35, 5.6, r"\textbf{inside}", "right")
    round_arrow(c, 5.9, 8.0, 0.75, 150, 30, width=2.4)
    for (u, v), (x, y), a, b, ink in (((6.9, 7.9), (9.4, 8.45), "the ring", "eight teeth: turns", TURN),
                                      ((8.0, 6.95), (9.4, 5.75), "the holder", "two passages: stands", BODY),
                                      ((6.05, 5.1), (9.4, 4.35), "the shaft", "crooked: turns", TURN), ((7.55, 2.9), (9.4, 2.95), "the head", "three pockets: stands", BODY)):
        c.segment((u, v), (x - 0.12, y), width=0.8)
        say(c, x, y, r"\textbf{" + a + "}", "right", ink)
        say(c, x, y - 0.45, b, "right")
    c.segment((2.9, 8.2), (2.9, 1.65), width=1.0)
    for y in (8.2, 1.65):
        c.segment((2.75, y), (3.05, y), width=1.0)
    say(c, 2.7, 4.3, "21 nm", "left")
    rect(c, 0.45, 0.45, 0.95, 0.75, tint(TURN, 0.4), TURN, 1.0)
    say(c, 1.1, 0.6, "turns", "right")
    rect(c, 2.45, 0.45, 2.95, 0.75, STAND, BODY, 1.0)
    say(c, 3.1, 0.6, "stands still", "right")
    say(c, 13.3, 0.6, "a sketch: only the height is measured", "left", "mutedtext")
