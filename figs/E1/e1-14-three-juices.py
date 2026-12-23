"""E1, Chapter 14, fig:day-three-juices. An empty graph for the three bands of the reader."""

from _e1 import page
from _e1_14 import say

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("e1-14-three-juices", size=(WIDE, 2.1), kind="graph",
        alt="An empty graph. The line of numbers goes from 0 to 70 mg of vitamin C in 100 mL. Three empty rows have the names pressed today, open for three days and from the carton.")
def three_juices(c):
    page(c, WIDE, 2.1)
    f = ph.Frame(c, (0, 70), (0, 3), box=(3.6, 1.2, 10.3, 5.1))
    f.axes("", "", xticks=[0, 10, 20, 30, 40, 50, 60, 70], yticks=[])
    say(c, 6.95, 0.35, "vitamin C in 100 mL (mg)")
    for k, words in enumerate(("from the carton", "open for three days", "pressed today")):
        say(c, 3.4, f(0, k + 0.5)[1], words, pos="left")
        c.segment(f(0, k + 1), f(70, k + 1), color="muted", width=0.6, dash="dashed")
