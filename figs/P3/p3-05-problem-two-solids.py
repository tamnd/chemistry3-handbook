"""P3, Chapter 5, fig:low-problem-solids. Heat capacity divided by temperature of two invented solids."""

from _p3_05 import HEAT, WORK, YRATIO, curve, draw, page, physics, top, words

from chb.figlib import WIDE, figure


def solid(top_, middle):
    return lambda T: top_ * T * T / (T**3 + middle**3)


@figure("p3-05-problem-two-solids", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="Heat capacity divided by temperature against temperature from 0 to 200 K. Solid A climbs to 0.44 at 38 K and falls to 0.12. Solid B climbs slowly to 0.26 at 190 K. The curves cross near 118 K.")
def two(c):
    page(c, WIDE, 3.0)
    f = physics.Frame(c, (0, 206), (0, 0.54), box=(1.1, 1.1, 10.5, 6.75))
    f.axes("", "", "", "", xticks=range(0, 201, 20), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5))
    a, b = solid(25, 30), solid(75, 150)
    area = [sum(g(T + 0.5) for T in range(200)) for g in (a, b)]
    assert abs(area[0] - 47.46) < 0.02 and abs(area[1] - 30.4) < 0.05, area
    assert (a(116) - b(116)) * (a(120) - b(120)) < 0
    draw(c, f, curve(a, 0, 200), HEAT)
    draw(c, f, curve(b, 0, 200), WORK, dash="dashed")
    words(c, *f(66, 0.42), "solid A", HEAT)
    words(c, *f(150, 0.285), "solid B", WORK)
    top(c, 7.2, YRATIO)
    words(c, 5.8, 0.35, "temperature in K")
