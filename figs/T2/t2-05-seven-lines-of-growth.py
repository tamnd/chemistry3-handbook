"""T2, Chapter 5, fig:cnv-seven-lines-of-growth. Seven quantities of a tank whose length grows ten times, with the power for each litre fixed."""

from _t2 import GREY, HEAT, MOLECULES, MOMENTUM, RIGHT, STILL, SUGAR, WATER, says, words
from _t2_05 import grow, logs, page

from chb.figlib import FULL, figure

LINES = (("wall", lambda k: k * k, HEAT, "100"), ("Reynolds number", lambda k: grow("power", k)["number"], WATER, "22"),
         ("mixing time", lambda k: grow("power", k)["time"], SUGAR, "4.6"), ("speed of the tip", lambda k: grow("power", k)["tip"], MOLECULES, "2.2"),
         ("power for each litre", lambda k: grow("power", k)["power"], RIGHT, "1"), ("turns in a second", lambda k: grow("power", k)["turns"], MOMENTUM, "0.22"),
         ("wall for each litre", lambda k: grow("power", k)["wall"], STILL, "0.1"))
assert [float(f"{f(10.0):.2g}") for _, f, _, _ in LINES] == [float(n) for *_, n in LINES]


@figure("t2-05-seven-lines-of-growth", size=(FULL, 3.4), kind="graph",
        alt="Seven straight lines start at 1 and end at ten times the length at 100, 22, 4.6, 2.2, 1, 0.22 and 0.1. The line for the "
            "power for each litre stays flat.")
def views(c):
    page(c, FULL, 3.4)
    g = logs(c, (1.5, 1.4, 8.6, 7.8), (0, 1), (-1.15, 2.15), "length of the tank, against the small one", "how many times", xs=(0, 1), ys=(-1, 0, 1, 2))
    for name, f, ink, n in LINES:
        c.path([g(1, 1), g(10, f(10.0))], color=ink, width=2.8 if n == "1" else 1.8)
        y = g(1, f(10.0))[1]
        words(c, 9.65, y, n, pos="left", colour=ink)
        words(c, 9.8, y, name, pos="right", colour=ink)
    c.circle(g(1, 1), 0.1, fill=GREY, color="ink", width=0.7)
    says(c, 13.2, 0.35, "computed")
