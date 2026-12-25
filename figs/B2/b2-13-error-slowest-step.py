"""B2, Chapter 13, error slowest step."""

from _b2 import cross, hook
from _b2_13 import DOWN, RIGHT, WRONG, balls, page, panel, wall, words

from chb.figlib import FULL, figure

H = 2.5


@figure("b2-13-error-slowest-step", size=(FULL, H), kind="drawing",
        alt="Left: ten arrive in front of a gate and six go through. The pile of balls is large, an arrow says that it grows, and a red cross marks the picture. Right: ten arrive and ten go through, the pile has a fixed size, and a green hook marks the picture.")
def f(c):
    page(c, FULL, H)
    for x, n, out, more, ink in ((0.2, 46, 6, 3, WRONG), (6.9, 26, 10, 5, RIGHT)):
        panel(c, x, 0.2, x + 6.35, 6.1, ink, 0.96)
        for y in (1.5, 4.0):
            c.segment((x + 0.3, y), (x + 6.05, y), color="ink", width=1.2)
        wall(c, x + 3.6, 1.5, 4.0, 0.5)
        balls(c, x + 0.35, 1.6, x + 3.45, 3.9, n, 11)
        balls(c, x + 3.8, 1.6, x + 6.0, 3.9, more, 3)
        c.arrow((x + 0.6, 4.45), (x + 1.9, 4.45), color=DOWN, width=2.0)
        words(c, x + 1.25, 4.85, "10 a minute")
        c.arrow((x + 4.3, 4.45), (x + 5.6, 4.45), color=DOWN, width=2.0)
        words(c, x + 4.95, 4.85, f"{out} a minute")
    words(c, 2.1, 0.85, "the pile grows and grows", WRONG)
    words(c, 8.8, 0.85, "the pile keeps its size", RIGHT)
    cross(c, 6.0, 5.65, 0.2)
    hook(c, 12.7, 5.65, 0.22)
