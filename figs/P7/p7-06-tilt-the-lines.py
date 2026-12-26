"""P7, Chapter 6, fig:ent-tilt-the-lines. Three lines through one voltage."""

from _p7 import page
from _p7_06 import F, ROOM, graph, say

from chb.figlib import FULL, MARK, figure

START, THREE = 222, ((62, "solid", "+62"), (0, "dashed", "0"), (-62, "dash dot", "−62"))
assert round(1000 * 62 / F * 35, 1) == 22.5


@figure("p7-06-tilt-the-lines", size=(FULL, 2.6), kind="graph",
        alt="Three straight lines that cross at 25 degrees Celsius and 222 millivolts. With an entropy of plus 62 joules for each kelvin and mole the line rises, with 0 it is level, and with "
            "minus 62 it falls.")
def tilt(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 60), (190, 250), (1.7, 1.25, 11.3, 5.7), (0, 10, 20, 30, 40, 50, 60), (190, 210, 230, 250), "temperature, °C", "voltage, mV")
    for s, dash, words in THREE:
        def line(t, s=s):
            return START + 1000 * s / F * (t - ROOM)
        f.curve(line, 0, 60, width=1.6, dash=dash, color="accent" if s < 0 else "ink")
        say(c, f(60, line(60)), words, gap=5, color="accent" if s < 0 else "ink")
    c.circle(f(ROOM, START), 0.1, fill="ink", layer=MARK)
    say(c, f(60, 250), "J/(K mol)", pos="above right", gap=2, color="mutedtext")
