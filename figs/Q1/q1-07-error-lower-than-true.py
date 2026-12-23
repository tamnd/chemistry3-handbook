"""Q1, Chapter 7, fig:gue-error-lower. The wrong picture of guesses around a target and the right one on one side of a line."""

from _q1_07 import FULL, GAIN, INK, KINETIC, SQUARE, TOTAL, page, text

from chb.figlib import figure

H = 2.5
RIGHT = (1.013, 1.081, 1.216, 1.333, 1.418)                        # the five hands of fig:gue-opening
assert min(RIGHT) > 1


@figure("q1-07-error-lower-than-true", size=(FULL, H), kind="story",
        alt="Left, crossed out: five guesses as dots on both sides of a line, the right energy. Right, with a tick: five guesses as dots, all over the line, one of them close to it.")
def lower(c):
    page(c, FULL, H)
    for x0, ys, col in ((0.7, (0.75, 0.66, 1.3, 1.12, 1.22), KINETIC), (7.4, (1.216, 1.081, 1.418, 1.333, 1.013), GAIN)):
        c.rounded_rect(x0, 0.9, x0 + 5.3, 5.3, 0.2, color=col, width=1.3)
        line = 2.75
        c.segment((x0 + 0.3, line), (x0 + 5.0, line), color=TOTAL, width=1.6)
        for i, y in enumerate(ys):
            p = (x0 + 0.85 + i * 0.9, line + (y - 1) * 4.6)
            c.segment((p[0], line), p, color=SQUARE, width=0.8, dash="dotted")
            c.point(p, color=SQUARE, r=3.6)
        text(c, x0 + 5.0, line, "the right energy", INK, "below left", gap=5)
    c.segment((0.85, 1.05), (5.85, 5.15), color=KINETIC, width=2.2)
    text(c, 3.35, 5.75, "not this", KINETIC)
    text(c, 10.05, 5.75, "but this", GAIN)
    text(c, 3.35, 0.4, "shots around a target", INK)
    text(c, 10.05, 0.4, "all on one side", INK)
