"""P5, Chapter 2, fig:jmp-three. State 1, the place from the middle, state 2, and the product of the three."""

from _p5_02 import (
    BACK,
    FULL,
    GREY,
    MINUS,
    Frame,
    box,
    figure,
    page,
    say,
    says,
    shaded,
    walls,
)

H = 3.3
ROWS = (("state 1", lambda x: box(1, x), 1.6), ("place", lambda x: x - 0.5, 0.6), ("state 2", lambda x: box(2, x), 1.6), ("product", lambda x: box(1, x) * (x - 0.5) * box(2, x), 0.6))


@figure("p5-02-three-functions-one-product", size=(FULL, H), kind="graph",
        alt="Four graphs, one below the other. State 1 is one hill above the line. The place is a straight line from minus on the left to plus on the right. State 2 is a hill on the left and a valley on the right. The product is below the line on both sides of the middle, with a shaded area.")
def draw(c):
    page(c, FULL, H)
    c.segment((7.0, 0.95), (7.0, 8.2), color="light", width=0.9, dash="dashed", layer=BACK)
    for k, (name, g, top) in enumerate(ROWS):
        y0 = 6.55 - 1.93 * k
        f = Frame(c, (0, 1), (-top, top), (3.4, y0, 10.6, y0 + 1.55))
        walls(c, f)
        shaded(c, f, g, 0, 1, width=1.4)
        say(c, 2.1, y0 + 0.78, name, pos="center", size="normalsize")
        if k:
            say(c, 0.75, y0 + 0.78, "×" if k < 3 else "=", pos="center", size="Large")
    say(c, 10.85, 7.3, "plus everywhere", color="mutedtext")
    say(c, 10.85, 5.4, "minus, then plus", color="mutedtext")
    say(c, 10.85, 3.45, "plus, then minus", color="mutedtext")
    say(c, 10.85, 1.7, "minus on both", color=MINUS)
    say(c, 10.85, 1.25, "sides", color=MINUS)
    say(c, 7.0, 0.55, "middle", pos="center", color=GREY)
    says(c, 13.3, 0.25, "calculated")
