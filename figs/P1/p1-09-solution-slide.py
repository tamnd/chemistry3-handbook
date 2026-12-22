"""P1, Chapter 9, fig:bon-solution-slide. The upper layer of KBr after each of the three pushes, seen from above."""

from _p1_09 import MARK, PUSH, tint

from chb.figlib import FULL, figure

PLUS, MINUS = "#8F40D4", "#661411"                  # potassium and bromide, as in fig:bon-problem-slide
CASES = (((1, 0), "arrow 1: equal over equal"), ((1, 1), "arrow 2: as before"), ((0.5, 0.5), "arrow 3: over the gap"))


def bottom(x, y):
    """The sign of the ion of the lower layer; before the push the ion above it has the other sign."""
    return -1 if (x + y) % 2 == 0 else 1


def after(move):
    """What the upper ion that started over (0, 0) finds below it: the signs of its nearest lower ions."""
    dx, dy = move
    near = [(0, 0), (1, 0), (0, 1), (1, 1)] if dx % 1 else [(dx, dy)]
    return -bottom(0, 0), [bottom(*p) for p in near]


assert after((1, 0)) == (1, [1]) and after((1, 1)) == (1, [-1]) and sum(after((0.5, 0.5))[1]) == 0


@figure("p1-09-solution-slide", size=(FULL, 2.35), panels=3, kind="crystal",
        alt="Three squares of large pale balls, the lower layer, with small balls of the upper layer on them. After arrow "
            "1 each small ball is over a large one of its own sign. After arrow 2 it is over one of the other sign, as "
            "at the start. After arrow 3 it is over the middle of four large ones, two of each sign.")
def solution_slide(*panels):
    for c, (move, words) in zip(panels, CASES, strict=True):
        c.view(-0.6, 3.3, -0.6, 3.3)
        c.caption = words
        for x in range(3):
            for y in range(3):
                s = bottom(x, y)
                c.circle((x, y), 0.5 if s < 0 else 0.42, fill=tint(MINUS if s < 0 else PLUS, 0.78), color="muted", width=0.5)
                c.label((x - 0.24, y + 0.25), "-" if s < 0 else "+", pos="center", size="scriptsize")
        for x in range(2):
            for y in range(2):
                s = -bottom(x, y)
                p = (x + move[0], y + move[1])
                c.circle(p, 0.19, fill=MINUS if s < 0 else PLUS, width=0.6)
                c.label(p, "-" if s < 0 else "+", pos="center", size="scriptsize", color="white")
        c.arrow((0, 0), move, color=PUSH if move == (1, 0) else MARK, width=1.8)
        c.point((0, 0), r=1.8, color=PUSH if move == (1, 0) else MARK)
