"""B2, Chapter 11, fig:mtc-road. The way of one H+ with the ring, from the side and from above."""

from _b2_11 import BODY, ELECTRON, PROTON, SMALL, TURN, page, proton, rect, ring, round_arrow, say, tint, wall
from chb.figlib import FULL, figure

H = 3.1


@figure("b2-11-road-of-one-proton", size=(FULL, H), kind="drawing",
        alt="Left, the wall from the side: the ring stands in it, and before it the pale holder with two narrow passages. The left one goes from "
            "outside down to the middle of the wall, the right one from the middle to the inside. A hydrogen ion comes in through the left one, goes "
            "around with the ring and leaves through the right one. Right, the same from above: seven teeth carry a hydrogen ion, one tooth between "
            "the two passages has a minus sign, and a long arrow goes clockwise around the ring.")
def draw(c):
    page(c, FULL, H)
    say(c, 3.3, 7.5, r"\textbf{from the side}")
    say(c, 9.9, 7.5, r"\textbf{from outside}")
    wall(c, 0.3, 6.3, 2.9, 4.9)
    c.rounded_rect(1.3, 2.55, 5.3, 5.25, 0.2, fill=tint(TURN, 0.5), color=TURN, width=1.5)
    for x in (1.62, 2.35, 4.25, 4.98):
        c.segment((x, 2.6), (x, 5.2), color=TURN, width=1.1)
    c.rounded_rect(2.0, 2.4, 4.6, 5.4, 0.15, fill=tint(BODY, 0.86), color=BODY, width=1.4)
    rect(c, 2.45, 3.6, 2.95, 5.44, "white")
    rect(c, 3.65, 2.36, 4.15, 4.2, "white")
    for x, y0, y1, e in ((2.45, 3.6, 5.4, 3.6), (3.65, 2.4, 4.2, 4.2)):
        c.path([(x, y0 if e == y1 else y1), (x, e), (x + 0.5, e), (x + 0.5, y0 if e == y1 else y1)], color=BODY, width=1.2)
    for u, v in ((1.0, 6.0), (1.9, 6.35), (3.6, 6.2), (4.5, 6.0), (5.6, 6.35)):
        proton(c, u, v)
    proton(c, 2.7, 6.15)
    c.arrow((2.7, 5.95), (2.7, 4.15), color=PROTON, width=1.8)
    proton(c, 2.7, 3.88)
    c.path([(2.3, 3.88), (0.95, 3.88)], color=PROTON, width=1.8, arrow="->")
    c.path([(5.65, 3.88), (4.32, 3.88)], color=PROTON, width=1.8, arrow="->")
    proton(c, 3.9, 3.88)
    c.arrow((3.9, 3.65), (3.9, 1.85), color=PROTON, width=1.8)
    proton(c, 3.9, 1.6)
    say(c, 0.35, 6.75, "outside", "right")
    say(c, 0.35, 1.6, "inside", "right")
    say(c, 3.3, 0.85, "in at the left, out at the right,", color="mutedtext")
    say(c, 3.3, 0.4, "and between them around the back", color="mutedtext")
    x, y = 9.3, 3.85
    c.rounded_rect(x + 1.62, y - 1.35, x + 2.75, y + 1.35, 0.15, fill=tint(BODY, 0.86), color=BODY, width=1.4)
    ring(c, x, y, 2.05, 8, 0.0, range(1, 8))
    round_arrow(c, x, y, 2.4, -48, -312, PROTON, 2.0)
    for s, t in ((-1, "in"), (1, "out")):
        c.circle((x + 1.93, y + s * 0.92), 0.2, fill="white", color=BODY, width=1.2)
        say(c, x + 2.45, y + s * 0.92, t)
    say(c, x + 2.95, y + 0.25, "one tooth", "right", ELECTRON, SMALL)
    say(c, x + 2.95, y - 0.2, "with a charge", "right", ELECTRON, SMALL)
    say(c, x, y + 0.22, "seven ride")
    say(c, x, y - 0.22, "in the oil")
    say(c, 9.9, 0.6, "one H⁺ in, one H⁺ out, one tooth on", color="mutedtext")
