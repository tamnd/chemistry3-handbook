"""P7, Chapter 14, fig:abs-walk-the-trip. The sum after each step, and its end under a glass."""

from _p7 import page
from _p7_14 import EV, HIGH, LEFT, SPLIT, graph, say

from chb.figlib import FULL, MARK, figure

GAP = LEFT["skin"] - LEFT["cluster"]
assert round(GAP, 1) == 16.1 and round(LEFT["skin"] / EV - LEFT["cluster"] / EV, 2) == 0.17


@figure("p7-14-walk-the-trip", size=(FULL, 2.9), kind="graph",
        alt="Left: the sum in kilojoules after each of three steps: 0, 203, 1517 and then 412.5 or 428.7, two dots that nearly touch. Right: the two ends on a stretched scale from 400 to 440.")
def walk(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 3.3), (0, 1600), (1.8, 1.25, 8.0, 6.4), (0, 1, 2, 3), (0, 400, 800, 1200, 1600), "steps done", "sum, kJ/mol", yl=["0", "400", "800", "1,200", "1,600"])
    way = [(0, 0), (1, SPLIT), (2, HIGH)]
    for end, dash in ((LEFT["cluster"], "dashed"), (LEFT["skin"], "solid")):
        c.polyline([f(*p) for p in [*way, (3, end)]], width=1.3, dash=dash)
        c.circle(f(3, end), 0.08, color="accent", fill="accent", layer=MARK)
    for p in way:
        c.circle(f(*p), 0.08, fill="ink", layer=MARK)
    say(c, f(1, SPLIT), "203.3", pos="right", gap=6)
    say(c, f(2, HIGH), "1517.0", pos="left", gap=6)
    g = graph(c, (0, 1), (400, 440), (10.1, 1.25, 12.9, 6.4), (), (400, 410, 420, 430, 440), "the end, stretched", "", grid=False)
    for name, words in (("skin", "4.44 V"), ("cluster", "4.28 V")):
        c.segment(g(0, LEFT[name]), g(0.5, LEFT[name]), width=1.8, color="accent")
        say(c, g(0.5, LEFT[name]), words, gap=4, color="accent")
