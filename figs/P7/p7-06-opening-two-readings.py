"""P7, Chapter 6, fig:ent-opening-two-readings. Two dots of a cell and the stair between them."""

from _p7 import page
from _p7_06 import POINTS, entropy, graph, say

from chb.figlib import FULL, MARK, figure

STEP = POINTS[30] - POINTS[20]
assert round(STEP, 2) == -6.53 and round(entropy(STEP / 10)) == -63


@figure("p7-06-opening-two-readings", size=(FULL, 2.5), kind="graph",
        alt="Two dots: 225.57 millivolts at 20 degrees Celsius and 219.04 millivolts at 30. A falling line goes through both. A stair between them has the words 10 K and -6.53 millivolts.")
def opening(c):
    page(c, FULL, 2.5)
    f = graph(c, (16, 34), (215, 230), (1.7, 1.25, 12.6, 5.45), (16, 18, 20, 22, 24, 26, 28, 30, 32, 34), (215, 220, 225, 230), "temperature, °C", "voltage, mV")
    f.curve(lambda t: POINTS[20] + STEP / 10 * (t - 20), 16, 34, width=1.1, color="muted")
    a, b = f(20, POINTS[20]), f(30, POINTS[30])
    c.path([a, (a[0], b[1]), b], width=0.8, color="accent")
    say(c, ((a[0] + b[0]) / 2, b[1]), "10 K", pos="below", gap=3, color="accent")
    say(c, (a[0], (a[1] + b[1]) / 2), "−6.53 mV", pos="left", gap=3, color="accent")
    for p, words in ((a, "225.57 mV"), (b, "219.04 mV")):
        c.circle(p, 0.1, fill="ink", layer=MARK)
        say(c, p, words, pos="above right", gap=4)
