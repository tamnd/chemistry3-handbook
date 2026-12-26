"""P5, Chapter 4, fig:shk-check-curve. Check question: two ladders and two valleys of invented molecules."""

from _p5_04 import (
    FULL,
    GREY,
    SHAKE,
    TURN,
    Frame,
    Valley,
    across,
    figure,
    line,
    math,
    page,
    say,
    says,
)

H = 2.6


@figure("p5-04-check-which-curve", size=(FULL, H), kind="graph",
        alt="Left, two ladders. Ladder A has the steps 3000, 2700, 2400 and 2100. Ladder B has the steps 2600, 2550, 2500 and 2450. Right, two valleys with the same lowest point. Valley 1 is narrow and shallow, valley 2 is wide and deep.")
def draw(c):
    page(c, FULL, H)
    a, b = Valley(3300, 150, 1.0, 120), Valley(2650, 25, 1.0, 120)
    f = Frame(c, (0, 2), (0, 11000), (0.4, 1.0, 6.0, 5.6))
    for k, (v, name, colour) in enumerate(((a, "A", TURN), (b, "B", SHAKE))):
        steps = [round(line(v.w, v.x, n) - line(v.w, v.x, n - 1)) for n in range(1, 5)]
        assert steps == [[3000, 2700, 2400, 2100], [2600, 2550, 2500, 2450]][k]
        for n in range(5):
            e = line(v.w, v.x, n)
            c.segment(f(0.1 + k, e), f(0.55 + k, e), color=colour, width=1.8)
            if n:
                say(c, *f(0.6 + k, e - steps[n - 1] / 2), str(steps[n - 1]), color=colour)
        say(c, *(f(0.32 + k, 0) - (0, 0.35)), f"ladder {name}", pos="center", size="normalsize")
    g = Frame(c, (60, 400), (0, 80000), (7.0, 1.35, 13.1, 5.6))
    across(c, g, (100, 200, 300, 400), "length, pm")
    for v, name, at in ((a, "1", 25500), (b, "2", 76500)):
        left = v.rest - math.log(1 + math.sqrt(76000 / v.depth)) / v.a
        g.curve(v, left, 400, color="ink", width=1.6, dash="solid" if name == "1" else "dashed")
        say(c, *g(345, at if name == "1" else 71500), f"valley {name}", pos="center", size="normalsize")
    c.segment(g(60, 0), g(60, 80000), color=GREY, width=0.8)
    says(c, 4.0, 0.2, "invented numbers, in cm⁻¹")
