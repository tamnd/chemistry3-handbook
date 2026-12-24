"""P6, Chapter 3, fig:prt-area. The heat capacity divided by the temperature, with its area in four slices."""

from _p6_03 import FACTOR, FILL, FULL, MANY, SMALL, graph, hatch, mole, page, tint, words

from chb.figlib import figure


@figure("p6-03-area-gives-the-same", size=(FULL, 2.8), kind="graph",
        alt="The heat capacity of two states divided by T, against T from 0 to 300 K. It has a narrow hump with its "
            "top near 37 K. The area is cut at 50, 100 and 200 K into four slices of 2.37, 2.12, 0.91 and 0.20 "
            "J/(K mol).")
def f(c):
    page(c, FULL, 2.8)
    y = lambda t: mole(t)[3] / t if t > 3 else 0.0
    f = graph(c, (1.7, 1.35, 12.6, 6.0), (0, 300), (0, 0.092), (0, 50, 100, 200, 300), (0, 0.04, 0.08), "temperature / K",
              "$C_V/T$ / (J/(K$^2$ mol))")
    total = 0.0
    for i, (a, b, want) in enumerate(((0, 50, 2.37), (50, 100, 2.12), (100, 200, 0.91), (200, 300, 0.20))):
        n = 400
        h = (b - a) / n
        area = sum(y(a + (j + 0.5) * h) for j in range(n)) * h
        assert abs(area - want) < 0.0051, area
        total += area
        xs = [a + (b - a) * j / 80 for j in range(81)]
        c.path([f(a, 0), *[f(x, y(x)) for x in xs], f(b, 0)], closed=True, color=None, fill=tint(MANY, 0.62 + 0.2 * (i % 2)), layer=FILL)
        c.segment(f(b, 0), f(b, y(b)), color=MANY, width=0.7)
        if i < 2:
            words(c, *f((34, 72)[i], (0.03, 0.022)[i]), f"{want:.2f}", size=SMALL)
        else:
            words(c, *f((a + b) / 2 - (5, 0)[i - 2], (0.0175, 0.008)[i - 2]), f"{want:.2f}", size=SMALL)
    assert abs(total - 5.60) < 0.0051
    f.curve(y, 0, 300, color=FACTOR, width=1.5, n=400)
    words(c, *f(190, 0.065), "all slices: 5.60 J/(K mol)", color=MANY)
