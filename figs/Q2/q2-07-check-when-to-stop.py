"""Q2, Chapter 7, fig:cnf-check-stop. Two invented searches: A finds its last new shape in try 22 of 100, B goes on to find new ones."""
from _q2_07 import FULL, HYBRID, WARN, figure, graph, page, words

A = (1, 2, 4, 7, 9, 15, 22)
B = (1, 2, 3, 5, 6, 8, 11, 13, 17, 20, 26, 31, 37, 45, 52, 58, 67, 75, 83, 92, 98)


@figure("q2-07-check-when-to-stop", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph with the number of tries from 0 to 100 to the right and the number of different shapes from 0 to 24 upwards. Line A climbs to 7 at try 22 and then stays flat. Line B climbs all the time and has 21 shapes at try 98.")
def stop(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.0, 1.15, 12.6, 5.95), (0, 100), (0, 24), range(0, 101, 10), range(0, 25, 4), "number of tries", "different shapes found")
    for name, new, col in (("A", A, HYBRID), ("B", B, WARN)):
        path, n = [f(0, 0)], 0
        for k in new:
            path += [f(k, n), f(k, n + 1)]
            n += 1
        c.path(path + [f(100, n)], color=col, width=1.9)
        words(c, *f(70, {"A": 8.6, "B": 19.4}[name]), name, color=col)
