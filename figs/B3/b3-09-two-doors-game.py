"""B3, Chapter 9, fig:rbs-game. The plan of the paper lab: 60 cards, two doors with a die, and a slip between them."""

from _b3 import EDGE, hook, page, tint
from _b3_01 import lines, words
from _b3_09 import RIGHTS, WRONGS, room
from chb.figlib import FULL, figure


def wavy(c, x, y, r=0.13):
    c.path([(x - r, y - 0.03), (x - r / 2, y + 0.07), (x, y), (x + r / 2, y - 0.07), (x + r, y + 0.03)], color=WRONGS, width=1.5)


def die(c, x, y, s=0.62):
    c.rounded_rect(x - s / 2, y - s / 2, x + s / 2, y + s / 2, 0.12, fill="white", color=EDGE, width=1.3)
    for a, b in ((-1, -1), (0, 0), (1, 1)):
        c.circle((x + 0.17 * a, y + 0.17 * b), 0.05, fill=EDGE, color=None)


@figure("b3-09-two-doors-game", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="From left to right: 30 cards with a hook and 30 with a wave, the first door with a die, a slip with the letters GTP, the second door with a die, and a box for the chain. Below each door: a hook falls off with a 1, a wave falls off with 2 to 6.")
def game(c):
    page(c, FULL, 2.7)
    for k in range(60):
        x, y = 0.4 + 0.42 * (k % 6), 6.05 - 0.45 * (k // 6)
        c.rounded_rect(x - 0.18, y - 0.19, x + 0.18, y + 0.19, 0.04, fill="white", color="#94A3B8", width=0.7)
        if (7 * k + k // 6) % 2:
            wavy(c, x, y)
        else:
            hook(c, x, y, 0.11, width=1.3)
    words(c, 1.45, 1.35, "30 hooks, 30 waves")
    for k, x in enumerate((4.6, 9.1)):
        c.path([(x - 0.3, 3.1), (x - 0.3, 5.3), (x + 0.3, 5.3), (x + 0.3, 3.1)], color=EDGE, width=2.4)
        die(c, x, 5.85)
        words(c, x + 0.5, 5.85, f"door {k + 1}", "right")
        c.arrow((x, 2.95), (x, 2.05), color=EDGE, width=1.2)
        words(c, x + 0.12, 2.5, "falls off", "right", "mutedtext")
        words(c, x, 1.7, "a hook with a 1", colour=RIGHTS)
        words(c, x, 1.2, "a wave with 2 to 6", colour=WRONGS)
    c.arrow((3.0, 4.1), (4.15, 4.1), color=EDGE, width=1.6)
    c.arrow((5.05, 4.1), (5.95, 4.1), color=EDGE, width=1.6)
    c.rounded_rect(6.1, 3.7, 7.45, 4.5, 0.06, fill=tint("#B45309", 0.85), color="#B45309", width=1.2)
    words(c, 6.78, 4.1, "GTP", colour="#B45309")
    words(c, 6.78, 3.35, "one slip", colour="mutedtext")
    c.arrow((7.6, 4.1), (8.65, 4.1), color=EDGE, width=1.6)
    c.arrow((9.55, 4.1), (10.9, 4.1), color=EDGE, width=1.6)
    room(c, 11.05, 3.1, 2.2, 2.2, "in the chain")
    for k in range(4):
        hook(c, 11.5 + 0.42 * k, 4.2, 0.13, width=1.6)
        hook(c, 11.5 + 0.42 * k, 3.6, 0.13, width=1.6)
    lines(c, 6.7, 0.5, ("The two doors have the same rule, and each door needs a new roll.",))
