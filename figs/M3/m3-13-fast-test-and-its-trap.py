"""M3, Chapter 13. Two invented reactions that change places between the oven and the shelf."""

import math

from _m3 import GREY, MARK, METAL, curve, page, panel, plot, root, says, words
from _m3_13 import A_WAY, B_WAY

from chb.figlib import FULL, figure


@figure("m3-13-fast-test-and-its-trap", size=(FULL, 3.4), kind="graph",
        alt="Graph with the temperature from 20 to 90 degrees Celsius to the right and the days until the plastic is ruined "
            "upwards, on a scale with powers of ten. The line of reaction A is steep and the line of reaction B is flat. They cross "
            "at 44 degrees. In the oven at 80 degrees A needs 20 days and B 200. At 25 degrees the dashed line of A promises 29 "
            "years, B needs 6.8 years, and both together 5.5 years.")
def views(c):
    page(c, FULL, 3.4)
    R = 8.314462618
    def days(E, d80):
        return lambda T: d80 * math.exp(E / R * (1 / (T + 273.15) - 1 / 353.15))
    A, B = days(100e3, 20), days(40e3, 200)
    both = lambda T: 1 / (1 / A(T) + 1 / B(T))
    assert (round(A(25) / 365.25), round(B(25) / 365.25, 1), round(both(25) / 365.25, 1)) == (29, 6.8, 5.5)
    meet = root(lambda T: A(T) - B(T), 30, 60)
    assert round(meet) == 44
    at = plot(c, (1.75, 1.7, 9.7, 7.4), (20, 90), (1, 4.4), range(20, 91, 10), range(1, 5), "temperature in °C", "days until the plastic is ruined", grid=True, ytick=lambda p: ("10", "100", "1000", "10,000")[p - 1])
    g = lambda f: lambda T: math.log10(f(T))
    curve(c, at, g(both), 21, 86.5, colour="#9CA3AF", width=5.0)
    curve(c, at, g(A), 62, 86.5, colour=A_WAY, width=2.0)
    curve(c, at, g(A), 21.5, 62, colour=A_WAY, width=2.0, dash="dashed")
    curve(c, at, g(B), 21, 88, colour=B_WAY, width=2.0)
    words(c, *at(85.5, 2.52), "B", colour=B_WAY)
    words(c, *at(77, 1.9), "A", colour=A_WAY)
    words(c, *at(43.5, 3.62), ["the promise"], colour=A_WAY)
    for f, col in ((A, A_WAY), (B, B_WAY), (both, METAL)):
        c.circle(at(25, math.log10(f(25))), 0.1, fill=col, color="#ffffff", width=0.7, layer=MARK)
    panel(c, 10.1, 2.4, 13.1, 7.3, "at 25 °C", colour=GREY)
    for y, name, t, col in ((6.0, "A", "29 years", A_WAY), (4.75, "B", "6.8 years", B_WAY), (3.5, "both", "5.5 years", METAL)):
        words(c, 11.6, y, [rf"\textbf{{{name}}}", t], colour=col)
    says(c, 13.2, 0.35, "computed from invented reactions")
