"""P5, Chapter 2, fig:jmp-police. The wrong picture, a guard at a door, and the right one, two areas that cancel."""

from _p5 import cross, hook
from _p5_02 import (
    FULL,
    GREY,
    RIGHT,
    WRONG,
    Frame,
    box,
    figure,
    math,
    page,
    say,
    says,
    shaded,
    step,
    walls,
)

H = 2.6


@figure("p5-02-wrong-police-officer", size=(FULL, H), kind="drawing",
        alt="Left, crossed out: a stick figure with a cap stands before a door with a sign that says no. Right: two graphs of a product. In the first, for the perfect model, the areas cancel exactly. In the second, for a box with a slope, a small rest is left.")
def draw(c):
    page(c, FULL, H)
    x = 1.0
    c.rounded_rect(2.6, 1.3, 4.3, 4.6, 0.05, color=GREY, width=1.6)
    c.circle((4.0, 2.9), 0.08, color=GREY, width=0.8, fill=GREY)
    say(c, 3.45, 3.6, "no", pos="center", size="Large", color=WRONG)
    c.circle((x, 3.8), 0.3, color="ink", width=1.4)
    c.polygon([(x - 0.42, 4.05), (x + 0.5, 4.05), (x + 0.3, 4.35), (x - 0.3, 4.35)], color="ink", width=1.0, fill="ink")
    c.segment((x, 3.5), (x, 2.3), width=1.8)
    c.segment((x, 2.3), (x - 0.4, 1.3), width=1.8)
    c.segment((x, 2.3), (x + 0.4, 1.3), width=1.8)
    c.path([(x - 0.5, 2.6), (x, 3.2), (x + 0.75, 3.5)], width=1.8)
    c.segment((x + 0.75, 3.35), (x + 0.75, 3.75), width=2.4)
    cross(c, 0.4, 5.6, 0.2)
    say(c, 0.8, 5.6, "somebody says no", color=WRONG, size="normalsize")
    c.segment((5.05, 0.8), (5.05, 5.9), color="light", width=0.9)
    hook(c, 5.6, 5.6)
    say(c, 6.0, 5.6, "two areas cancel", color=RIGHT, size="normalsize")
    tilt = 0.14

    def low(s):
        return math.sqrt(1 - tilt ** 2) * box(1, s) + tilt * box(2, s)

    assert abs(step(1, 3)) < 1e-9
    for x0, state, words in ((5.6, lambda s: box(1, s), "a perfect model: zero"), (9.8, low, "a real thing: a small rest")):
        f = Frame(c, (0, 1), (-0.62, 0.62), (x0, 1.7, x0 + 3.4, 4.7))
        walls(c, f)
        shaded(c, f, lambda s, g=state: g(s) * (s - 0.5) * box(3, s), 0, 1, width=1.3)
        c.segment(f(0.5, -0.6), f(0.5, 0.6), color="light", width=0.9, dash="dashed")
        say(c, x0 + 1.7, 1.2, words, pos="center")
    says(c, 13.3, 0.35, "calculated: 1 to 3 in a box, and with a little of state 2 mixed in")
