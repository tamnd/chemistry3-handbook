"""P5, Chapter 2, fig:jmp-stands-still. State 1 of a box at four moments: its hand turns, its density does not change."""

from _p5_02 import (
    FULL,
    GREY,
    JUMP,
    Frame,
    box,
    figure,
    hand,
    math,
    page,
    say,
    says,
    tint,
    walls,
)
from chb.figlib import BACK

H = 2.35


@figure("p5-02-one-state-stands-still", size=(FULL, H), kind="graph",
        alt="Four moments of state 1. Above, the wave function as a hill, lower hill, flat line and valley, with a clock hand that turns: twelve, half past one, three, six. Below, the density: the same hill four times.")
def draw(c):
    page(c, FULL, H)
    say(c, 0.05, 4.1, "wave", color="mutedtext")
    say(c, 0.05, 1.7, "density", color="mutedtext")
    for k, turn in enumerate((0.0, 0.125, 0.25, 0.5)):
        x0 = 1.9 + 2.95 * k
        f = Frame(c, (0, 1), (-1.5, 1.5), (x0, 3.15, x0 + 2.15, 5.05))
        walls(c, f)
        f.curve(lambda x, t=turn: box(1, x) * math.cos(math.tau * t), 0, 1, color=JUMP, width=1.5)
        hand(c, x0 + 1.07, 5.45, 0.3, math.tau * turn)
        g = Frame(c, (0, 1), (0, 2.2), (x0, 1.0, x0 + 2.15, 2.4))
        walls(c, g)
        c.path([g(0, 0), *(g(i / 60, box(1, i / 60) ** 2) for i in range(61))], closed=True, color=GREY, width=1.3, fill=tint(GREY, 0.7), layer=BACK)
    c.arrow((1.9, 0.45), (6.0, 0.45), color=GREY, width=0.8)
    say(c, 6.15, 0.45, "time", color="mutedtext")
    says(c, 13.3, 0.45, "calculated from state 1")
