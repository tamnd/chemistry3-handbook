"""P7, Chapter 6, fig:ent-check-which-slope. Three invented cells for the questions."""

from _p7 import page
from _p7_06 import F, ROOM, graph, say

from chb.figlib import FULL, figure

THREE = (("A", 400, 0.50, 1), ("B", 490, -0.25, 2), ("C", 445, 0.0, 1))
assert [round(z * F * s / 1000) for _, _, s, z in THREE] == [48, -48, 0]


@figure("p7-06-check-which-slope", size=(FULL, 2.6), kind="graph",
        alt="Three lines of the voltage against the temperature from 0 to 60 degrees Celsius. A rises from 387.5 to 417.5 millivolts, with one electron. B falls from 496 to 481 millivolts, with two "
            "electrons. C stays at 445 millivolts, with one electron.")
def three(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 60), (380, 500), (1.7, 1.25, 10.6, 5.7), (0, 10, 20, 30, 40, 50, 60), (380, 400, 420, 440, 460, 480, 500), "temperature, °C", "voltage, mV")
    for name, e, s, z in THREE:
        def line(t, e=e, s=s):
            return e + s * (t - ROOM)
        f.curve(line, 0, 60, width=1.7)
        say(c, f(60, line(60)), f"{name}, {'one electron' if z == 1 else 'two electrons'}", gap=5)
