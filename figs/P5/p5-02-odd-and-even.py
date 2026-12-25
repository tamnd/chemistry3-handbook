"""P5, Chapter 2, fig:jmp-odd-even. Six products of lower state, place and upper state in a box: open doors and closed doors."""

from _p5 import cross, hook
from _p5_02 import (
    FULL,
    GREY,
    RIGHT,
    WRONG,
    Frame,
    box,
    figure,
    page,
    say,
    says,
    shaded,
    step,
    walls,
)

H = 3.1
PAIRS = ((1, 2), (1, 4), (2, 3), (1, 3), (1, 5), (2, 4))


@figure("p5-02-odd-and-even", size=(FULL, H), kind="graph",
        alt="Six shaded graphs. Upper row, open doors: 1 to 2, 1 to 4 and 2 to 3, where the left half and the right half have the same shape. Lower row, closed doors: 1 to 3, 1 to 5 and 2 to 4, where the right half is the left half turned over, so that the areas cancel.")
def draw(c):
    page(c, FULL, H)
    for k, (a, b) in enumerate(PAIRS):
        x0, y0 = 1.9 + 3.95 * (k % 3), 4.55 - 3.35 * (k // 3)
        f = Frame(c, (0, 1), (-0.65, 0.65), (x0, y0, x0 + 3.35, y0 + 2.1))
        walls(c, f)
        c.segment(f(0.5, -0.65), f(0.5, 0.65), color="light", width=0.9, dash="dashed")
        shaded(c, f, lambda x, a=a, b=b: box(a, x) * (x - 0.5) * box(b, x), 0, 1, width=1.2)
        say(c, x0 + 1.67, y0 + 2.5, f"from {a} to {b}", pos="center", size="normalsize")
        assert (abs(step(a, b)) > 1e-3) == (k < 3)
    for y, words, colour in ((5.6, "open", RIGHT), (2.25, "closed", WRONG)):
        say(c, 0.8, y - 0.1, words, pos="center", color=colour, size="normalsize")
    hook(c, 0.8, 6.1)
    cross(c, 0.8, 2.75, 0.18)
    say(c, 1.9, 0.6, "orange: plus. Blue: minus. The place is counted from the middle.", color=GREY)
    says(c, 13.3, 0.2, "calculated")
