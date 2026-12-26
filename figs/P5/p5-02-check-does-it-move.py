"""P5, Chapter 2, fig:jmp-check-move. Three mixtures of two states of a box, at the start and half a swing later. The states
are not named, because the reader decides from the pictures."""

from _p5_02 import FULL, GREY, JUMP, Frame, figure, math, mixed, page, say, says, walls

H = 2.1
PAIRS = ((2, 3), (1, 5), (2, 4))


@figure("p5-02-check-does-it-move", size=(FULL, H), kind="graph",
        alt="Three graphs, A, B and C, of the density in a box, each with a full line for the start and a dashed line for half a swing later. In A the dashed line is the mirror image of the full one, with the high hill on the other side. In B and in C each line is the same on the left and on the right.")
def draw(c):
    page(c, FULL, H)
    for k, (a, b) in enumerate(PAIRS):
        x0 = 0.4 + 4.45 * k
        f = Frame(c, (0, 1), (0, 4.3), (x0, 1.05, x0 + 3.75, 4.25))
        walls(c, f)
        c.segment(f(0.5, 0), f(0.5, 4.2), color="light", width=0.8, dash="dashed")
        f.curve(lambda x, a=a, b=b: mixed(a, b, x, 0.0), 0, 1, color="ink", width=1.4)
        f.curve(lambda x, a=a, b=b: mixed(a, b, x, math.pi), 0, 1, color=JUMP, width=1.4, dash="dashed")
        say(c, x0 + 0.15, 4.75, "ABC"[k], size="Large")
    c.segment((0.4, 0.4), (1.2, 0.4), width=1.4)
    say(c, 1.35, 0.4, "at the start")
    c.segment((4.0, 0.4), (4.8, 0.4), color=JUMP, width=1.4, dash="dashed")
    say(c, 4.95, 0.4, "half a swing later", color=JUMP)
    c.segment((8.6, 0.4), (9.2, 0.4), color=GREY, width=0.8, dash="dashed")
    say(c, 9.35, 0.4, "middle", color=GREY)
    says(c, 13.3, 0.4, "calculated")
