"""A1, Chapter 11, fig:cal-arch. The forty points of the load cell of Pontius with their line, and what is left."""

from _a1_11 import ANALYTE, STRUT, best, dots, page, plot, pontius, rests

from chb.figlib import FULL, figure

X, Y = pontius()
P, Q, SD, RR, D = best(X, Y)
assert (round(P, 5), round(Q, 5), round(SD, 5), round(RR, 5)) == (0.00615, 0.72210, 0.00217, 0.99999)


@figure("a1-11-line-and-its-arch", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Left: forty points in twenty pairs lie on a straight line from 0 to 3 million units of load, and no eye sees a fault. Right: what is left of the same points, from -0.005 to 0.005. The "
            "points make a smooth arch: low at both ends and high in the middle.")
def arch(c):
    page(c, FULL, 2.75)
    f = plot(c, (0.95, 1.3, 6.0, 5.75), (0, 3.1), (0, 2.3), (0, 1, 2, 3), (0, 1, 2), "load, million units", "what the cell shows")
    f.curve(lambda t: P + Q * t, 0, 3.1, color="ink", width=1.1)
    dots(f, X, Y, r=0.07)
    g = plot(c, (7.9, 1.3, 13.1, 5.75), (0, 3.1), (-0.005, 0.005), (0, 1, 2, 3), (-0.004, -0.002, 0, 0.002, 0.004), "load, million units", "what is left",
             yl=("$-0.004$", "$-0.002$", "0", "0.002", "0.004"))
    rests(g, X, D, r=0.07, stem=False)
    c.text((3.5, 0.02 + 0.0 + 6.62), "$r^2 = 0.99999$", color=ANALYTE)
    c.text((10.5, 6.62), STRUT + "more than 200 times as tall", color=ANALYTE)
