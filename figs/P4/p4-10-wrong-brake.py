"""P4, Chapter 10, fig:whl-wrong. A catalyst comes back after each round; an inhibitor is spent."""

from _p4_10 import BACK, FORWARD, FULL, GREY, HIDDEN, ball, lines, page, pill, ring, way

from chb.figlib import figure


@figure("p4-10-wrong-brake", size=(FULL, 2.65), kind="drawing",
        alt="Left, a catalyst on a ring: a substance goes in, a product comes out, and the catalyst is back. Right, a row of four boxes with an "
            "inhibitor in each. Three have caught a carrier and are spent, and one is left.")
def wrong(c):
    page(c, FULL, 2.65)
    p, r = (3.1, 3.35), 1.45
    c.text((3.1, 6.35), "a catalyst comes back", pos="center", color=FORWARD)
    c.text((10.0, 6.35), "an inhibitor is spent", pos="center", color=BACK)
    ring(c, p, r, 65, -60)
    ring(c, p, r, -120, -245)
    pill(c, p[0], p[1] + r, "catalyst", FORWARD, 0.95)
    lines(c, p[0], p[1] - r + 0.15, "at work", color=FORWARD)
    way(c, (p[0] + 2.7, p[1] + 1.0), (p[0] + r + 0.1, p[1] + 0.35), width=1.2)
    way(c, (p[0] - r - 0.1, p[1] + 0.35), (p[0] - 2.7, p[1] + 1.0), width=1.2)
    c.text((p[0] + 2.2, p[1] + 1.35), "in", pos="center")
    c.text((p[0] - 2.2, p[1] + 1.35), "out", pos="center")
    c.text((p[0], 0.65), "round after round", pos="center", color="muted")
    for i in range(4):
        x, spent = 7.6 + 1.6 * i, i < 3
        colour = GREY if spent else BACK
        c.rounded_rect(x - 0.62, 2.35, x + 0.62, 4.6, 0.12, color=colour, width=1.0, fill="white")
        ball(c, x, 2.95, "In", colour, 0.36)
        if spent:
            ball(c, x, 3.78, "X", HIDDEN, 0.36)
        c.text((x, 1.95), "spent" if spent else "left", pos="center", color=colour)
        if spent:
            way(c, (x, 5.6), (x, 4.7), color=HIDDEN, width=1.3)
    c.text((13.35, 5.3), "carriers", pos="left", gap=0, color=HIDDEN)
    c.text((10.0, 0.65), "one for each carrier, until it is empty", pos="center", color="muted")
