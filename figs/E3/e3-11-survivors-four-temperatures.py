"""E3, Chapter 11, fig:hur-survivors. Lines of survivors of Salmonella in curd. It is the static twin of slide-time-and-temperature."""

from _e3_11 import COLD, COMPUTED, CURD, FULL, HEAT, SUGAR, figure, graph, page, tens, words


@figure("e3-11-survivors-four-temperatures", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Share of living Salmonella against time from 0 to 40 minutes, on a scale with powers of ten down to one in a million. Four "
            "straight lines from 1. At 54 degrees the line has lost two and a half powers of ten after 40 minutes. At 60 degrees it reaches one "
            "in a million after 27 minutes, at 65 degrees after 10 minutes and at 70 degrees after 5 minutes.")
def survivors(c):
    page(c, FULL, 2.9)
    ticks, names = tens(-6, 0)
    f = graph(c, (0, 40), (-6, 0), (1.5, 1.3, 12.1, 6.3), [0, 10, 20, 30, 40], ticks, "time in minutes", "share that is left", yl=names)
    for t, color, where in ((54, COLD, (31, -1.6)), (60, COMPUTED, (21.0, -4.2)), (65, SUGAR, (9.6, -5.2)), (70, HEAT, (0.4, -5.5))):
        d = CURD["Salmonella"][t]
        end = min(40, 6 * d)
        f.trace([0, end], [0, -end / d], color, 2.0)
        x, y = f.P(where)
        words(c, x, y, f"{t} °C", pos="right", color=color)
