"""A1, Chapter 9, fig:grv-heat-steps. The mass of 25.00 mg of blue copper sulfate against the temperature, for the problem."""

from _a1_09 import STRUT
from _a1_09_heat import MASS, H, draw

from chb.figlib import FULL, figure


@figure("a1-09-problem-heat-steps", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve of mass against temperature with four flat pieces: 25.00 milligrams up to 55 degrees, 21.39 from 75 to 100 degrees, 17.78 from 125 to 200 degrees, and 15.98 from 230 degrees. Between them the curve goes down.")
def problem(c):
    f = draw(c)
    for t, m, up in ((22, MASS[0], -1), (78, MASS[1], 1), (150, MASS[2], 1), (250, MASS[3], 1)):
        c.text((f(t, m)[0], f(t, m)[1] + 0.3 * up), STRUT + f"{m:.2f}", pos="right")
