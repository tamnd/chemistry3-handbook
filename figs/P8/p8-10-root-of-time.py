"""P8, Chapter 10, fig:stl-root-of-time. The typical way of three grains against the time."""

from _p8_10 import BLUE, DAY, GRAIN, STRUT, TEAL, Paper, dot, page, says, way, words

from chb.figlib import figure


@figure("p8-10-root-of-time", size=(5.3, 3.2), kind="graph", aspect="auto",
     alt="Three parallel rising lines on paper with steps of ten. The typical way against the time from one second to ten days, for grains of 10 nm, 100 nm and 1 µm. In a time a hundred times as long each grain gets ten times as far.")
def root_of_time(c):
    page(c, 5.3, 3.2)
    p = Paper(c, (1.9, 11.2), (1.5, 7.1), (1, 1e6), (0.1, 3e4), xlog=True, ylog=True)
    p.bottom([1, 60, 3600, DAY, 10 * DAY], "time", ["1 s", "1 min", "1 h", "1 day", "10 days"], grid=True)
    p.left([0.1, 1, 10, 100, 1000, 1e4], "typical way to one side", ["0.1 µm", "1 µm", "10 µm", "0.1 mm", "1 mm", "1 cm"], grid=True)
    for d, n, col, dash in ((1e-8, "10 nm", BLUE, "solid"), (1e-7, "100 nm", TEAL, "dashed"), (1e-6, "1 µm", GRAIN, "dash dot")):
        p.curve(lambda t, d=d: way(d, t) * 1e6, 1, 1e6, color=col, width=2.0, dash=dash)
        q = p.at(1e6, way(d, 1e6) * 1e6)
        c.text((q[0] + 0.15, q[1]), STRUT + n, pos="right", color=col, gap=0)
    q, r = p.at(100, way(1e-7, 100) * 1e6), p.at(1e4, way(1e-7, 1e4) * 1e6)
    c.path([q, (r[0], q[1]), r], color="ink", width=0.9)
    words(c, (q[0] + r[0]) / 2, q[1] - 0.28, "100 times", size="small")
    c.text((r[0] + 0.1, (q[1] + r[1]) / 2 - 0.1), STRUT + "10 times", pos="right", size="small", gap=0)
    says(c, 13.2, 7.75, "computed for water at 25 °C")
