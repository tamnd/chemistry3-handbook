"""P5, Chapter 2, fig:jmp-check-zero. Four pairs of functions from invented formulas for the question which product has no area."""

from _p5_02 import FULL, GREY, JUMP, Frame, area, figure, math, page, say, says

H = 2.5
PAIRS = (("A", lambda x: math.exp(-6 * x * x), lambda x: 3.2 * x * math.exp(-4 * x * x)),
         ("B", lambda x: 0.8 * math.exp(-8 * x * x), lambda x: 1.3 * math.cos(2.6 * math.pi * x) * math.exp(-2.5 * x * x)),
         ("C", lambda x: 3.0 * x * math.exp(-4 * x * x), lambda x: -2.4 * math.sin(2 * math.pi * x) * math.exp(-1.5 * x * x) * 0.4),
         ("D", lambda x: math.exp(-6 * x * x), lambda x: math.exp(-9 * (x - 0.35) ** 2)))


@figure("p5-02-check-find-the-zero", size=(FULL, H), kind="graph",
        alt="Four pictures with a lower and an upper function about a dashed middle line. A: below a hill in the middle, above a valley at the left and a hill at the right. B: below a hill, above a high hill with a valley and a low hill on each side. C: below a valley and a hill, above a curve that is turned over at the middle line. D: below a hill in the middle, above a hill that stands to the right.")
def draw(c):
    page(c, FULL, H)
    for k, (name, low, up) in enumerate(PAIRS):
        x0 = 1.55 + 3.02 * k
        total = area(lambda s, low=low, up=up: low(2 * s - 1) * (2 * s - 1) * up(2 * s - 1))
        assert (abs(total) < 1e-9) == (name in "BC"), (name, total)
        for y0, g, colour in ((1.1, low, "ink"), (3.45, up, JUMP)):
            f = Frame(c, (-1, 1), (-1.1, 1.4), (x0, y0, x0 + 2.6, y0 + 2.0))
            c.segment(f(-1, 0), f(1, 0), color=GREY, width=0.7)
            f.curve(g, -1, 1, color=colour, width=1.6)
        c.segment((x0 + 1.3, 1.0), (x0 + 1.3, 5.4), color="light", width=0.9, dash="dashed")
        say(c, x0 + 0.05, 5.75, name, size="Large")
    say(c, 0.05, 4.3, "upper", color=JUMP)
    say(c, 0.05, 1.95, "lower")
    say(c, 0.05, 0.4, "dashed: the middle", color=GREY)
    says(c, 13.3, 0.4, "drawn from invented formulas")
