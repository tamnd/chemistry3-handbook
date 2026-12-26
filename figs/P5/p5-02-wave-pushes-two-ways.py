"""P5, Chapter 2, fig:jmp-two-ways. One field at four moments, and its two pulls on a molecule with a plus end and a minus end."""

from _p5_02 import FULL, GREY, MARK, MINUS, PLUS, SHAKE, figure, page, say, says

H = 1.95
FIELD = (1.0, 0.45, -0.45, -1.0)


def pole(c, x, y, sign, colour, r=0.27):
    c.circle((x, y), r, color=colour, width=1.0, fill="white", layer=MARK)
    say(c, x, y, "$+$" if sign > 0 else "$-$", pos="center", color=colour)


@figure("p5-02-wave-pushes-two-ways", size=(FULL, H), kind="drawing",
        alt="Four moments. At the top the field: a long arrow up, a short one up, a short one down, a long one down. Below each a molecule that lies level, with a plus end and a minus end. The plus end is pulled with the field, the minus end against it, with arrows of the same length.")
def draw(c):
    page(c, FULL, H)
    say(c, 0.1, 4.0, "the field", color="mutedtext")
    say(c, 0.1, 1.9, "the pulls", color="mutedtext")
    for k, e in enumerate(FIELD):
        x = 3.2 + 3.0 * k
        for d in (-0.45, 0, 0.45):
            c.arrow((x + d, 4.0 - 0.6 * e), (x + d, 4.0 + 0.6 * e), color=SHAKE, width=1.2)
        c.segment((x - 0.62, 1.9), (x + 0.62, 1.9), color=GREY, width=2.4)
        for s, colour in ((1, PLUS), (-1, MINUS)):
            y = 1.9 + 0.27 * (1 if s * e > 0 else -1)
            c.arrow((x + 0.62 * s, y), (x + 0.62 * s, y + 0.95 * s * e), color=colour, width=1.5)
            pole(c, x + 0.62 * s, 1.9, s, colour)
        if k:
            c.segment((x - 1.5, 0.6), (x - 1.5, 4.7), color="light", width=0.7)
    c.arrow((2.2, 0.35), (6.2, 0.35), color=GREY, width=0.8)
    say(c, 6.35, 0.35, "time", color="mutedtext")
    says(c, 13.3, 0.35, "drawn")
