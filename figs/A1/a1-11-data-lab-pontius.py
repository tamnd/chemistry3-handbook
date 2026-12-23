"""A1, Chapter 11, fig:cal-data-pontius. Two sheets for the data lab, with the first points in place."""

from _a1_11 import ANALYTE, STRUT, dots, page, plot, pontius, best

from chb.figlib import FULL, figure

x, y = pontius()
a, b, *_ = best(x, y)
LEFT = [i for i in range(20) if round(x[i], 2) in (0.15, 0.75, 1.5, 2.25, 3.0)]
MEAN = [(x[i], 1000 * ((y[i] + y[i + 20]) / 2 - a - b * x[i])) for i in range(20)]
assert len(LEFT) == 5 and [round(v, 2) for _, v in MEAN[:3]] == [-4.11, -2.91, -1.66]


@figure("a1-11-data-lab-pontius", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Left: five points of the load cell on a straight row from 0.1 to 2.2. Right: empty axes for the residuals from -5 to 5 thousandths over the same loads. Three points are in place at the left: -4.1, -2.9 and -1.7; "
            "a pencil shows where to go on.")
def sheets(c):
    page(c, FULL, 2.5)
    f = plot(c, (0.9, 1.3, 6.2, 5.2), (0, 3.2), (0, 2.4), (0, 1, 2, 3), (0, 1, 2), "load, million units", "deflection")
    dots(f, [x[i] for i in LEFT], [y[i] for i in LEFT], ANALYTE, 0.1)
    g = plot(c, (7.8, 1.3, 13.2, 5.2), (0, 3.2), (-6, 6), (0, 1, 2, 3), (-4, -2, 0, 2, 4), "load, million units", r"what is left, $\times 10^{-3}$", yl=("$-4$", "$-2$", "0", "2", "4"))
    c.segment(tuple(g(0, 0)), tuple(g(3.2, 0)), color="ink", width=1.1)
    dots(g, [p for p, _ in MEAN[:3]], [q for _, q in MEAN[:3]], ANALYTE, 0.1)
    c.arrow(tuple(g(0.52, -1.0)), tuple(g(0.85, 0.7)), color="muted", width=1.2, dash="dashed")
    c.text(tuple(g(0.95, 1.1)), STRUT + "go on", pos="right", color="mutedtext")
