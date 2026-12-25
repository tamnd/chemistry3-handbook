"""A3, Chapter 10: check read a flight."""

from _a3_10 import ANALYTE, Graph, hill, many, page, words
from chb.figlib import FULL, figure


@figure("a3-10-check-read-a-flight", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A record of a race from 4.5 to 7.5 microseconds. Hill P stands at 5.04, hill Q at 5.98 and the tall hill R at 7.110 "
            "microseconds. An enlarged piece between 7.08 and 7.15 shows a small hill S at 7.128 beside R.")
def check_read_a_flight(c):
    page(c, FULL, 2.75)
    f = lambda t: hill(t, 5.04, 0.010, 0.3) + hill(t, 5.98, 0.010, 0.62) + hill(t, 7.110, 0.010, 1.0) + hill(t, 7.128, 0.010, 0.11)
    g = Graph(c, (4.5, 7.5), (0, 1.2), (0.7, 1.35, 7.4, 4.3), [4.5, 5, 5.5, 6, 6.5, 7, 7.5], [], "time, µs", "signal")
    c.path([g(*p) for p in many(f, 4.5, 7.5, 2400)], color=ANALYTE, width=1.4)
    for t, h, s, v in ((5.04, 0.3, "P", "5.04"), (5.98, 0.62, "Q", "5.98"), (7.11, 1.0, "R", "7.110")):
        x, y = g(t, h)
        words(c, x, y + 0.62, s)
        words(c, x, y + 0.25, v, "mutedtext")
    z = Graph(c, (7.09, 7.145), (0, 1.2), (9.1, 1.35, 4.0, 4.3), [7.10, 7.12, 7.14], [], "time, µs", "the end, enlarged")
    c.path([z(*p) for p in many(f, 7.09, 7.145, 500)], color=ANALYTE, width=1.6)
    words(c, z(7.11, 1)[0], z(0, 1)[1] + 0.3, "R")
    words(c, z(7.128, 0)[0], z(0, 0.11)[1] + 0.62, "S")
    words(c, z(7.128, 0)[0] + 0.1, z(0, 0.11)[1] + 0.25, "7.128", "mutedtext")
    words(c, 0.2, 0.3, "model", "mutedtext", "right")
