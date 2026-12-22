"""F1, Chapter 2, fig:lgs-prob-paper. Three samples on semi-logarithmic paper. Sample C holds two kinds of atoms."""

from _f1_02 import BLUE, GREEN, VIOLET, lg, log_lines

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def a(t):
    return 700 * 2 ** (-t / 12)


def b(t):
    return 300 * 2 ** (-t / 30)


def mixed(t):
    return 900 * 2 ** (-t / 2) + 100 * 2 ** (-t / 20)


assert [round(mixed(t)) for t in (0, 1, 2, 3, 4, 6, 8, 10, 20, 30, 40)] == [1000, 733, 543, 408, 312, 194, 132, 99, 51, 35, 25]
assert [round(100 * 2 ** (-t / 20)) for t in (1, 2, 3, 4, 6, 8)] == [97, 93, 90, 87, 81, 76]


@figure("f1-02-prob-paper", size=(FULL, 3.0), kind="graph",
        alt="A semi-logarithmic plot of counts per minute from 10 to 1,000 against the time from 0 to 40 hours. Samples A and B are straight "
            "lines. Sample C falls steeply at first, bends between 5 and 15 hours, and then falls slowly.")
def prob_paper(c):
    f = ph.Frame(c, (0, 40), (1, 3.05), box=(0, 0, 18.6, 9.6))
    log_lines(c, f, 1, 3)
    f.axes("t", r"\text{counts per minute}", r"\mathrm{h}", "", xticks=range(0, 41, 10), yticks=(1, 2, 3), yticklabels=("10", "100", r"1{,}000"),
           over=0.25)
    for fn, colour, name in ((a, BLUE, "A"), (b, GREEN, "B"), (mixed, VIOLET, "C")):
        c.curve(f.fn(lambda t, fn=fn: lg(fn(t)), 0, 40, n=200), color=colour, width=1.8)
        c.label(f(40, lg(fn(40))), rf"\text{{{name}}}", pos="right", gap=5, color=colour)
