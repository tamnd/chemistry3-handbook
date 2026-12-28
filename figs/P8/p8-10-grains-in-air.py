"""P8, Chapter 10, fig:stl-in-air. Two metres of still air."""

from _p8_10 import AIR, BLUE, DAY, G, GRAIN, STRUT, YEAR, Paper, dot, fall_in_air, page, says, slip

from chb.figlib import figure


@figure("p8-10-grains-in-air", size=(5.3, 3.2), kind="graph", aspect="auto",
     alt="On paper with steps of ten a falling line shows the time for 2 m of still air against the diameter. At 10 µm it is 11 minutes, at 1 µm 16 hours, at 0.1 µm 27 days. A thin line without the slip lies higher for the small ones.")
def grains_in_air(c):
    page(c, 5.3, 3.2)
    p = Paper(c, (2.2, 12.7), (1.5, 7.1), (1e-8, 1e-4), (3, 1e10), xlog=True, ylog=True)
    p.bottom([1e-8, 1e-7, 1e-6, 1e-5, 1e-4], "diameter", ["10 nm", "0.1 µm", "1 µm", "10 µm", "100 µm"], grid=True)
    p.left([10, 60, 3600, DAY, 30 * DAY, YEAR, 100 * YEAR], "time for 2 m", ["10 s", "1 min", "1 h", "1 day", "1 month", "1 year", "100 years"], grid=True)
    p.curve(lambda d: 2 / (1000 * G * d * d / (18 * AIR)), 1e-8, 1e-4, color=GRAIN, width=1.0)
    p.curve(lambda d: 2 / fall_in_air(d), 1e-8, 1e-4, color=BLUE, width=2.2)
    for d, n in ((1e-7, "27 days"), (1e-6, "16 h"), (1e-5, "11 min")):
        q = p.at(d, 2 / fall_in_air(d))
        dot(c, q, "square", BLUE)
        c.text((q[0] - 0.2, q[1] - 0.25), STRUT + n, pos="left", gap=0)
    c.text((p.at(3e-8, 1)[0] + 0.15, p.at(1e-7, 2 / (1000 * G * 9e-16 / (18 * AIR)))[1] + 0.15), STRUT + "without the slip", pos="right", color=GRAIN, gap=0)
    says(c, 13.2, 7.75, "computed for still air")
