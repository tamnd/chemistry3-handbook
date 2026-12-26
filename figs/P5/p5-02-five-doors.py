"""P5, Chapter 2, fig:jmp-doors. Five ways in which a forbidden line opens a little, each with an example and a size."""

from _p5 import molecule
from _p5_02 import FULL, GREY, JUMP, MINUS, PLUS, SHAKE, figure, math, page, say

H = 3.4


def one(c, x, y):
    molecule(c, x - 0.42, y - 0.1, "N", "N", bond=0.5, angle=80, light=False)
    molecule(c, x + 0.42, y + 0.05, "N", "N", bond=0.5, angle=15, light=False)


def two(c, x, y):
    c.path([(x - 0.7, y + 0.42), (x - 0.7, y - 0.15), (x + 0.7, y - 0.45), (x + 0.7, y + 0.42)], width=1.6)
    c.arrow((x - 0.35, y + 0.3), (x + 0.35, y + 0.3), color=SHAKE, width=1.4)


def three(c, x, y):
    for s, word, colour in ((-0.6, "$+$", PLUS), (0, "$-$", MINUS), (0.6, "$+$", PLUS)):
        c.circle((x + s, y + 0.12), 0.24, color=colour, width=0.9, fill="white")
        say(c, x + s, y + 0.12, word, pos="center", color=colour)
    c.path([(x - 1.0 + k / 20, y - 0.38 + 0.1 * math.sin(math.pi * (k / 20 - 1))) for k in range(41)], color=SHAKE, width=1.2)


def four(c, x, y):
    c.path([(x + 0.7 * math.cos(math.tau * k / 60), y - 0.1 + 0.25 * math.sin(math.tau * k / 60)) for k in range(61)], color=GREY, width=1.0)
    c.arrow((x, y - 0.45), (x, y + 0.45), color=JUMP, width=2.2)


def five(c, x, y):
    c.segment((x - 0.75, y - 0.2), (x, y + 0.15), color=GREY, width=2)
    c.segment((x, y + 0.15), (x + 0.75, y - 0.2), color=GREY, width=2)
    for s, d in ((-0.75, -0.2), (0, 0.15), (0.75, -0.2)):
        c.circle((x + s, y + d), 0.16, color="ink", width=0.7, fill="#D5D9DE")
        c.arrow((x + s, y + d + (0.2 if s == 0 else -0.2)), (x + s, y + d + (0.45 if s == 0 else -0.45)), color=SHAKE, width=1.2)


ROWS = ((one, "neighbours", "two molecules touch", "dense nitrogen", "grows with each meeting"), (two, "a field from outside", "left and right differ", "a box with a slope", "square of the field"),
        (three, "a wave with an end", "it pulls at a quadrupole", "carbon monoxide", "1.3 × 10⁻⁹ of the dipole band"), (four, "the magnet of the light", "it turns a spin or an orbit", "hydrogen, 21 cm", "10⁻⁴ of a dipole of 1 D"),
        (five, "a shake", "the molecule is crooked", "pale metal ions in water", "see I2"))


@figure("p5-02-five-doors", size=(FULL, H), kind="drawing",
        alt="A table with five drawings. Neighbours: two molecules of nitrogen touch. A field from outside: a box with a slope. A wave with an end: plus, minus, plus above a wave, 1.3 times ten to the minus nine of the dipole band. The magnet of the light: an arrow through a ring, ten to the minus four of one debye. A shake: a crooked molecule.")
def draw(c):
    page(c, FULL, H)
    for x, t in ((2.5, "what opens the door"), (7.0, "example"), (13.3, "size")):
        say(c, x, 8.2, t, color="mutedtext", pos="left" if x > 13 else "right")
    c.segment((0.1, 7.85), (13.36, 7.85), width=0.9)
    for k, (pic, name, how, example, size) in enumerate(ROWS):
        y = 7.1 - 1.52 * k
        pic(c, 1.2, y)
        say(c, 2.5, y + 0.25, name, size="normalsize")
        say(c, 2.5, y - 0.28, how, color="mutedtext")
        say(c, 7.0, y, example)
        say(c, 13.3, y, size, pos="left")
        c.segment((0.1, y - 0.76), (13.36, y - 0.76), color="light", width=0.7)
