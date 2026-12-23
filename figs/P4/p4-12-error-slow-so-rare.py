"""P4, Chapter 12, fig:cro-error-slow. The wrong picture of a liquid, with empty room, and the right one, full."""

from _p4_12 import BACK, FORWARD, FULL, crowd, page, partner, water

from chb.figlib import figure

R, W, H = 0.25, 6.0, 4.9
PLACES = (("A", 0.9, 0.8), ("B", 1.9, 3.9), ("A", 3.1, 2.4), ("B", 3.62, 2.42), ("A", 5.0, 4.1), ("B", 5.2, 1.0), ("A", 1.2, 2.5), ("B", 3.4, 0.6))


@figure("p4-12-error-slow-so-rare", size=(FULL, 2.7), kind="particles",
        alt="Two boxes with the same four A and four B at the same places. In the left box, marked as the wrong idea, there is nothing between them. In the right box, "
            "marked as a liquid, grey water molecules fill all the room, and one A and one B stand side by side in a ring of them.")
def slow(c):
    page(c, FULL, 2.7)
    for x0, words, colour, full in ((0.2, "the wrong idea", BACK, False), (7.2, "a liquid", FORWARD, True)):
        c.text((x0 + W / 2, 6.35), words, color=colour)
        c.rounded_rect(x0 - 0.05, 0.75, x0 + W + 0.05, 0.85 + H, 0.1, color="muted", width=0.7)
        spots = [(who, x0 + x, 0.8 + y) for who, x, y in PLACES]
        if full:
            for p in crowd((x0, 0.8, x0 + W, 0.8 + H), R, fixed=[(x, y, 0.26) for _, x, y in spots], seed=4, spread=1.03, shake=0.4):
                water(c, *p, R)
        for who, x, y in spots:
            partner(c, x, y, who, 0.26)
        c.text((x0 + W / 2, 0.3), "each pushes only seldom" if not full else "each pushes all the time", color=colour)
