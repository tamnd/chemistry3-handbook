"""P5, Chapter 2, fig:jmp-areas. The product of lower state, place and upper state for 1 to 2 and for 1 to 3."""

from _p5_02 import (
    FULL,
    GREY,
    MINUS,
    PLUS,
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

H = 2.2


@figure("p5-02-area-of-the-product", size=(FULL, H), kind="graph",
        alt="Two graphs. For 1 to 2 there are two shaded areas, both below the line, and they add up to minus 0.180. For 1 to 3 there are four shaded pieces, plus and minus on the left and minus and plus on the right, and they add up to zero.")
def draw(c):
    page(c, FULL, H)
    for k, (b, title) in enumerate(((2, "from 1 to 2"), (3, "from 1 to 3"))):
        x0 = 0.5 + 6.7 * k
        f = Frame(c, (0, 1), (-0.6, 0.6), (x0, 1.4, x0 + 5.6, 4.4))
        walls(c, f)
        c.segment(f(0.5, -0.6), f(0.5, 0.6), color="light", width=0.9, dash="dashed")
        shaded(c, f, lambda x, b=b: box(1, x) * (x - 0.5) * box(b, x), 0, 1, width=1.4)
        say(c, x0 + 2.8, 5.0, title, pos="center", size="normalsize")
        total = step(1, b)
        say(c, x0 + 2.8, 0.85, "all together: −0.180" if k == 0 else "all together: 0", pos="center", color=MINUS if k == 0 else GREY)
        assert round(total, 3) == (-0.180 if k == 0 else 0)
        for x in (0.25, 0.75) if k == 0 else (0.18, 0.41, 0.59, 0.82):
            v = box(1, x) * (x - 0.5) * box(b, x)
            say(c, *f(x, 0.55 * v), "$+$" if v > 0 else "$-$", pos="center", color=PLUS if v > 0 else MINUS, size="normalsize")
    say(c, 0.5, 0.3, "place in the box, counted from the middle", color="mutedtext")
    says(c, 13.3, 0.3, "calculated")
