"""P5, Chapter 4, fig:shk-parabola. The curve of Morse for hydrogen chloride and the parabola with the same bend."""

from _p5_04 import (
    FULL,
    GREY,
    SHAKE,
    Frame,
    across,
    figure,
    line,
    math,
    page,
    rung,
    say,
    says,
    upright,
    valley,
)

H = 3.0


@figure("p5-04-parabola-and-valley", size=(FULL, H), kind="graph",
        alt="One graph of energy against the length of the bond of hydrogen chloride, from 80 to 350 picometres. A dashed parabola goes up without an end. A solid curve follows it near the bottom, bends away and becomes level at 43,000 per centimetre. The rungs of the parabola have equal steps, the rungs of the curve come closer together towards the top.")
def draw(c):
    page(c, FULL, H)
    h = valley("HCl")
    f = Frame(c, (60, 360), (0, 52000), (1.7, 1.2, 12.9, 6.6))
    across(c, f, (100, 150, 200, 250, 300, 350), "length of the bond, pm")
    upright(c, f, (0, 10000, 20000, 30000, 40000), "energy, cm⁻¹", form="{:,}")
    c.segment(f(60, h.depth), f(360, h.depth), color=GREY, width=0.8, dash="dotted")
    say(c, *(f(300, h.depth) + (0, 0.28)), "two atoms apart: 42,990", pos="center", color=GREY)
    f.curve(h.parabola, 127.46 - 1.06 / h.a, 127.46 + 1.06 / h.a, color=GREY, width=1.2, dash="dashed")
    f.curve(h, h.walls(51000)[0] if h.depth > 51000 else 127.46 - math.log(1 + math.sqrt(51000 / h.depth)) / h.a, 360, color=SHAKE, width=1.8)
    for v in range(28):
        e = rung(h.w, h.x, v)
        a, b = h.walls(e)
        c.segment(f(a, e), f(min(b, 360), e), color=SHAKE, width=0.6)
    for v in range(16):
        e = h.w * (v + 0.5)
        b = math.sqrt(e / h.depth) / h.a
        c.segment(f(127.46 - b, e), f(127.46 - b - 5, e), color=GREY, width=0.9)
    say(c, *f(192, 50000), "parabola", color=GREY)
    say(c, *f(272, 33000), "curve of Morse", color=SHAKE)
    for k, word in enumerate(("equal", "rungs")):
        say(c, *f(63, 15500 - 3600 * k), word, color=GREY)
    assert round(line(h.w, h.x, 1), 1) == 2886.0
    says(c, 6.4, 0.25, "calculated from two lines")
