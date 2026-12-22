"""P2, Chapter 13, fig:sea-lab-fizz-count. The pH of five cups while sparkling water goes in, and the simulated lab."""

from _p2_08_lab import shade
from _p2_13 import MARK
from _p2_13_lab import DOSES, ERROR, EXACT, HEIGHT, MEANS, READINGS, REFERENCE, SALT, SLOPE, STOCK, cup

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

COLOURS = "real"   # the strip at the axis has the colours of the juice

assert READINGS == [[1.8, 3.5, 8.6, 15.9, 21.6], [1.0, 4.9, 8.2, 16.2, 25.2]] and SALT == [0.6, 0.7]
assert round(SLOPE, 1) == 3.7 and round(ERROR, 1) == 0.1 and round(HEIGHT, 1) == 1.0 and round(-HEIGHT / SLOPE, 2) == -0.26
assert round(HEIGHT / SLOPE * STOCK * 10, 1) == 1.6 and round((EXACT[4] - EXACT[1]) / 5, 1) == 3.5
assert abs(REFERENCE - 6.9) < 0.02


@figure("p2-13-lab-fizz-count", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="Two graphs. Left: the pH of five cups falls from about 8.3 while sparkling water goes in, fastest with no soda and "
            "slowest with 6 mL. A horizontal line at pH 6.9 is the colour of the cup R, and the curves meet it at 1, 5, 8, 15 and 22 g. "
            "Right: the grams that were needed against the millilitres of soda water, two simulated readings for each cup, on a rising "
            "line that meets the axis a little left of zero.")
def lab_fizz_count(c):
    f = pl.Frame(c, (0, 27), (6.2, 8.5), box=(1.0, 0.7, 7.0, 4.9))
    f.axes("\\mathrm{g}", "\\mathrm{pH}", xticks=(0, 5, 10, 15, 20, 25), yticks=(6.5, 7, 7.5, 8, 8.5))
    for k in range(46):                                # the colour of the juice at each pH, beside the axis
        lo = 6.2 + 0.05 * k
        a, b = f(26.0, lo), f(27, lo + 0.052)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=shade(lo + 0.025))
    c.segment(f(0, REFERENCE), f(26, REFERENCE), color=MARK, width=1.0, dash="dashed")
    c.text(f(27.1, REFERENCE), "R", pos="right", gap=2, color=MARK)
    c.text((3.9, -0.05), "sparkling water", pos="center")
    for ml, g in zip(DOSES, EXACT):
        xs = [0.1 * k for k in range(251)]
        c.path([f(x, cup(ml, x)) for x in xs if cup(ml, x) > 6.2], width=1.4)
        c.points([f(g, REFERENCE)], color=MARK, r=2.4)
        c.text(f(g, REFERENCE), str(ml), pos="above right", gap=3, halo=True)
    g = pl.Frame(c, (-0.8, 6.6), (0, 27), box=(9.0, 0.7, 14.9, 4.9))
    g.axes("\\mathrm{mL}", "\\mathrm{g}", xticks=(0, 1, 2, 4, 6), yticks=(0, 5, 10, 15, 20, 25))
    c.segment(g(-HEIGHT / SLOPE, 0), g(6.5, HEIGHT + 6.5 * SLOPE), color=MARK, width=1.6)
    c.segment(g(0, 0), g(0, 27), color="muted", width=0.6)
    for row, x in zip(READINGS, (-0.06, 0.06)):
        c.points([g(n + x, v) for n, v in zip(DOSES, row)], color="ink", r=2.4)
    c.points([g(n, v) for n, v in zip(DOSES, MEANS)], color=MARK, r=1.6)
    c.text((11.9, -0.05), "soda water B", pos="center")
    c.text((9.6, 5.25), "of sparkling water", pos="right", gap=0)
    c.text(g(-0.62, 23.5), "simulated", pos="right", gap=0, color="muted", tick=True)
