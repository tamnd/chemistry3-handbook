"""F1, Chapter 13, fig:num-three-guesses. Three curves of pH against soda, for the reader to choose from."""

import math

from _f1_13 import FOURTH, MINUS, PLUS

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def steps(x, places):
    """A curve that climbs from 2 to 10, with one steep place at each number of places."""
    return 2 + sum(8 / len(places) * (0.25 * x / 3 + 0.75 / (1 + math.exp(-(x - p) / 0.035))) for p in places)


@figure("f1-13-three-guesses", size=(FULL, 2.2), kind="graph",
        alt="Three empty-looking graphs of pH against moles of soda for each mole of citric acid, from 0 to 3. In A the curve has three "
            "steep steps, at 1, 2 and 3. In B it climbs slowly and has one steep step at 3. In C it is a straight ramp with no step.")
def three_guesses(c):
    for i, (name, colour, places) in enumerate((("A", PLUS, (0.97, 1.97, 2.93)), ("B", MINUS, (2.93,)), ("C", FOURTH, None))):
        f = ph.Frame(c, (0, 3), (0, 11), box=(6.9 * i, 0, 6.9 * i + 5.3, 4.6))
        f.axes("", "", "", "", xticks=(0, 1, 2, 3), yticks=(), over=0.25)
        c.curve(f.fn((lambda x: 2 + 8 * x / 3) if places is None else (lambda x, p=places: steps(x, p)), n=400), color=colour, width=1.8)
        c.label(f(0, 11), r"\mathrm{pH}", pos="above right", gap=2)
        c.text(f(0.3, 9.3), name, pos="right", gap=0, color=colour, size="large")
        c.text(f(1.5, -3.1), "soda", pos="center")
    c.view(-0.4, 20.0, -1.6, 5.4)
