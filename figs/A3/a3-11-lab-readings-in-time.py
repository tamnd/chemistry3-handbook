"""A3, Chapter 11: lab readings in time."""

from _a3_11 import ANALYTE, GREY, Graph, model, page, tint
from chb.figlib import FULL, figure


@figure("a3-11-lab-readings-in-time", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with squares: voltage from 60 to 240 millivolts against the time from 0 to 80 seconds. Two points are drawn, "
            "227.7 millivolts at the start and 131.1 after 10 seconds.")
def lab_readings_in_time(c):
    page(c, FULL, 3.0)
    g = Graph(c, (0, 85), (60, 240), (1.6, 1.3, 11.4, 5.5), [0, 10, 20, 30, 40, 50, 60, 70, 80], [60, 100, 140, 180, 220], "seconds in the rain water", "voltage, mV")
    for s in range(0, 86, 5):
        c.segment(g(s, 60), g(s, 240), color=tint(GREY, 0.7 if s % 10 else 0.45), width=0.5, layer=0)
    for v in range(60, 241, 10):
        c.segment(g(0, v), g(85, v), color=tint(GREY, 0.75 if v % 20 else 0.5), width=0.5, layer=0)
    for s, v in ((0, 227.7), (10, 131.1)):
        c.circle(g(s, v), 0.13, fill=ANALYTE, color=ANALYTE, width=0.8, layer=3)
    model(c, 13.0, 7.2)
