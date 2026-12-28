"""E3, Chapter 11, fig:hur-equal. Pairs of time and temperature with the same effect in the curd."""

from _e3_11 import COMPUTED, CURD, FULL, curd_line, dot, figure, graph, lines, math, page


@figure("e3-11-equal-treatments", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Time in minutes on a scale with powers of ten against the temperature from 45 to 75 degrees. A line falls from about 430 "
            "minutes at 48 degrees to 4 minutes at 70 degrees. Five dots near it show six times the measured D: 550, 96, 27, 9.7 and "
            "4.8 minutes.")
def equal(c):
    page(c, FULL, 2.8)
    a, b = curd_line("Salmonella")
    f = graph(c, (45, 75), (0, 3), (1.5, 1.3, 12.6, 6.1), [45, 50, 55, 60, 65, 70, 75], [0, 1, 2, 3], "temperature in °C", "time in minutes", yl=["1", "10", "100", "1000"])
    f.trace([46, 74], [a * t + b + math.log10(6) for t in (46, 74)], COMPUTED, 2.0)
    for t, d in CURD["Salmonella"].items():
        dot(c, f.P((t, math.log10(6 * d))))
    lines(c, *f.P((67, 2.35)), ["longer or hotter:", "more than six powers"])
    lines(c, *f.P((52.5, 0.6)), ["shorter or cooler:", "less than six powers"])
