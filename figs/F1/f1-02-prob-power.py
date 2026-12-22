"""F1, Chapter 2, fig:lgs-prob-power. A rate that goes with the power 1.5 of the concentration, on two papers."""

from _f1_02 import BLUE, RED, lg, log_lines

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

POINTS = [(x, 0.020 * x ** 1.5) for x in (10, 20, 50, 100, 200)]
assert [f"{r:.3g}" for _, r in POINTS] == ["0.632", "1.79", "7.07", "20", "56.6"]
assert round(lg(56.6 / 0.63) / lg(20), 2) == 1.50


@figure("f1-02-prob-power", size=(FULL, 2.7), kind="graph",
        alt="The same five points twice. On ordinary axes, with the concentration to 200 millimoles per litre and the rate to 60, they lie on a curve "
            "that bends up. On axes with powers of ten they lie on a straight line.")
def prob_power(c):
    f = ph.Frame(c, (0, 210), (0, 62), box=(0, 0, 7.8, 8.2))
    f.axes("c", "r", r"\mathrm{mmol/L}", r"\mathrm{mmol/(L\,h)}", xticks=(0, 100, 200), yticks=(0, 20, 40, 60), over=0.25)
    c.points([f(*p) for p in POINTS], color=RED, r=3.2)
    g = ph.Frame(c, (0.9, 3), (-1, 2), box=(12.2, 0, 19.0, 8.2))
    log_lines(c, g, -1, 2)
    log_lines(c, g, 1, 3, axis="x")
    g.axes("c", "r", r"\mathrm{mmol/L}", r"\mathrm{mmol/(L\,h)}", xticks=(1, 2, 3), xticklabels=("10", "100", r"1{,}000"), yticks=(-1, 0, 1, 2),
           yticklabels=("0.1", "1", "10", "100"), over=0.25)
    c.points([g(lg(x), lg(r)) for x, r in POINTS], color=BLUE, r=3.2)
