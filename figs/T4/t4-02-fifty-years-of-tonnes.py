"""T4, Chapter 2, fig:fed-fifty-years-of-tonnes. Salt, phosphate rock, ammonia and sulfur of the world from 1970 to 2022, data/T4/tonnes-over-time."""

from _t4_02 import FULL, MASS, figure, graph, page, says, words, years


@figure("t4-02-fifty-years-of-tonnes", size=(FULL, 3.0), kind="graph",
        alt="Four rising lines from 1970 to about 2020 in million tonnes. Salt goes from 146 to 282, phosphate rock from 95 to 221, ammonia counted as nitrogen from 39 to 150, sulfur from 42 to 80.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.1, 1.3, 9.6, 6.5), (1970, 2022), (0, 320), [1970, 1980, 1990, 2000, 2010, 2020], [0, 100, 200, 300], "year", "million tonnes in one year")
    colours = {"salt": "#6D28D9", "phosphate rock": "#C2410C", "ammonia": MASS, "sulfur": "#A16207"}
    for name, row in years().items():
        c.path([f(y, m) for y, m in row], color=colours[name], width=2.0, dash="dashed" if name == "ammonia" else "solid")
        last = [m for y, m in row if y == 2020][0]
        words(c, 9.8, f(2020, last)[1], name + (", as N" if name == "ammonia" else ""), pos="right", colour=colours[name])
    says(c, 13.4, 7.2, "counted, U.S. Geological Survey")
