"""P5, Chapter 2, fig:jmp-long. A thick layer, and an atom that waits in a crowd or in an empty place."""

from _p5 import cross, hook, photon
from _p5_02 import FULL, GREY, JUMP, MARK, RIGHT, SHAKE, figure, page, say, says, tint

H = 3.0


def dot(c, x, y, colour=GREY, r=0.11):
    c.circle((x, y), r, color=colour, width=0.8, fill=tint(colour, 0.5), layer=MARK)


@figure("p5-02-long-tube-or-long-wait", size=(FULL, H), kind="drawing",
        alt="Above: light goes through a short layer of gas and arrives nearly as strong. Light goes through a long layer and arrives weaker. Below: an excited atom in a crowd is hit by a neighbour and gives no light. An excited atom in an empty place waits and gives a photon.")
def draw(c):
    import random
    page(c, FULL, H)
    dice = random.Random(4)
    for y, x1, end in ((6.4, 4.6, 0.30), (5.1, 10.6, 0.13)):
        c.rounded_rect(3.3, y - 0.45, x1, y + 0.45, 0.1, color=GREY, width=1.0, fill=tint(GREY, 0.92))
        for k in range(round(11 * (x1 - 3.3))):
            c.circle((dice.uniform(3.45, x1 - 0.15), y + dice.uniform(-0.35, 0.35)), 0.04, color=GREY, width=0.3, fill=GREY)
        c.polygon([(1.9, y - 0.32), (3.2, y - 0.32), (3.2, y + 0.32), (1.9, y + 0.32)], color=SHAKE, width=0, fill=tint(SHAKE, 0.45))
        c.polygon([(x1 + 0.1, y - end), (x1 + 1.2, y - end), (x1 + 1.2, y + end), (x1 + 0.1, y + end)], color=SHAKE, width=0, fill=tint(SHAKE, 0.45))
        c.arrow((x1 + 1.2, y), (x1 + 1.6, y), color=SHAKE, width=1.4)
    say(c, 6.5, 6.4, "almost nothing is missing", color="mutedtext")
    say(c, 0.1, 6.4, "thin layer")
    say(c, 0.1, 5.1, "thick layer")
    c.segment((0.1, 4.2), (13.36, 4.2), color="light", width=0.8)
    for x0, crowd, words, more in ((0.1, True, "in a crowd", "hit before it can shine"), (7.0, False, "in an empty place", "it waits, and it shines")):
        c.rounded_rect(x0 + 0.1, 1.55, x0 + 6.1, 3.85, 0.1, color=GREY, width=0.9)
        x, y = x0 + 1.7, 2.7
        if crowd:
            for dx, dy in ((0.35, 0.75), (-0.9, 0.5), (-0.55, -0.7), (0.8, -0.65), (1.35, 0.6), (1.8, -0.3), (2.5, 0.45), (2.75, -0.7), (3.5, 0.1), (3.9, -0.75), (3.9, 0.8), (-1.2, -0.35)):
                dot(c, x + dx, y + dy)
            c.arrow((x + 1.05, y + 0.02), (x + 0.2, y + 0.0), color=GREY, width=1.2)
            dot(c, x + 1.15, y + 0.02)
        else:
            photon(c, (x + 0.3, y), (x + 3.6, y), JUMP, waves=6)
        dot(c, x, y, JUMP, 0.17)
        say(c, x0 + 0.65, 1.05, words + ": " + more, color=RIGHT if not crowd else "ink")
        (cross if crowd else hook)(c, x0 + 0.3, 1.05, 0.15)
    says(c, 13.3, 0.35, "drawn")
