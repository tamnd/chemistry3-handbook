"""I2, Chapter 10, fig:stb-stair. The standard Gibbs energies of the six steps, -RT ln K at 303.15 K, from log K of Bjerrum 1945."""
import math

from _i2 import STRUT, page
from _i2_10 import AMMONIA, Frame

from chb.figlib import FULL, figure

H = 2.9
POWER = 8.314462618e-3 * 303.15 * math.log(10)


@figure("i2-10-six-steps-on-a-stair", size=(FULL, H), aspect="auto", kind="graph",
        alt="A stair that goes down from left to right with seven treads, for zero to six ammonia. The steps are 16.2, 13.0, 10.0, 6.9, 4.4 and 0.2 "
            "kJ/mol high. The last step can hardly be seen.")
def stair(c):
    page(c, FULL, H)
    fall = [POWER * v for v in AMMONIA["Ni"]]
    assert [round(v, 1) for v in fall] == [16.2, 13.0, 10.0, 6.9, 4.4, 0.2]
    f = Frame(c, 1.6, 1.0, 12.9, 6.6, (0, 7), (-60, 0))
    f.axes((), [-60, -40, -20, 0], grid=False)
    c.text((1.6, 6.98), "Gibbs energy in kJ/mol", pos="right", gap=0)
    level = 0
    for n in range(7):
        c.segment(f.at(n, level), f.at(n + 1, level), color="#475569", width=2.2)
        c.label((f.x(n + 0.5), f.low - 0.14), str(n), pos="below", gap=1, size="footnotesize", tick=True)
        if n < 6:
            mid = f.y(level - fall[n] / 2)
            if n < 5:
                c.arrow(f.at(n + 1, level), f.at(n + 1, level - fall[n]), color="#1D4ED8", width=1.8)
                c.label((f.x(n + 1) + 0.15, mid), f"-{fall[n]:.1f}", pos="right", gap=0, color="#1D4ED8")
            else:
                c.label((f.x(n + 1), f.y(level) + 0.3), f"-{fall[n]:.1f}", pos="center", gap=0, color="#1D4ED8")
            level -= fall[n]
    c.text((12.9, 0.28), STRUT + "ammonia at the nickel ion", pos="left", gap=0)
