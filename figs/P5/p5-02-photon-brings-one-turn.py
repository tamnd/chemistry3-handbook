"""P5, Chapter 2, fig:jmp-one-turn. Three ways to add the unit of the photon to the turning of a molecule."""

from _p5_02 import FULL, GREY, SHAKE, TURN, WRONG, figure, math, page, say, says

H = 2.3
UNITS = 0.85


@figure("p5-02-photon-brings-one-turn", size=(FULL, H), kind="drawing",
        alt="Three pictures. A green arrow of two units stands for the turning before. An orange arrow of one unit is the photon. In the first it points the same way, and the sum is three units. In the second it points back, and the sum is one unit. In the third it stands aside, and the sum is two units in a new direction, crossed out for a stick.")
def draw(c):
    page(c, FULL, H)
    y = 1.55
    turn = 2 * math.asin(0.25)
    for k, (title, tip, res) in enumerate((("one more", (0, 3 * UNITS), "$J = 3$"), ("one less", (0, UNITS), "$J = 1$"), ("same length", (2 * UNITS * math.sin(turn), 2 * UNITS * math.cos(turn)), "$J = 2$"))):
        x = 1.6 + 4.6 * k
        a, b = (x, y), (x, y + 2 * UNITS)
        c.arrow(a, b, color=TURN, width=2.2)
        e = (x + tip[0], y + tip[1])
        if k == 1:
            c.arrow((x + 0.28, b[1]), (x + 0.28, e[1]), color=SHAKE, width=2.0, dash="dashed")
            say(c, x + 0.42, b[1] - 0.4, "photon", color=SHAKE)
        else:
            c.arrow(b, e, color=SHAKE, width=2.0, dash="dashed")
            say(c, *((x + 0.2, b[1] + 0.42) if k == 0 else (x - 0.15, b[1] + 0.3)), "photon", color=SHAKE)
        say(c, x - 0.2, y + UNITS, "$J = 2$", pos="left", color=TURN)
        x2 = x + 1.6
        if k < 2:
            c.arrow((x2, y), (x2, y + tip[1]), width=2.2)
            say(c, x2 + 0.2, y + tip[1] / 2, res)
        else:
            c.arrow(a, e, width=2.2)
            say(c, x + 0.75, y + 0.75, res)
            c.segment((x + 1.9, y + 1.0), (x + 2.3, y + 1.4), color=WRONG, width=1.8)
            c.segment((x + 1.9, y + 1.4), (x + 2.3, y + 1.0), color=WRONG, width=1.8)
        say(c, x + 0.4, 1.0, title, pos="center", size="normalsize")
    say(c, 11.0, 0.55, "closed for a stick", pos="center", color=WRONG)
    say(c, 0.2, 5.4, "green: before. Black: after.", color=GREY)
    says(c, 13.3, 0.2, "drawn")
