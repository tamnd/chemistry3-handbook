"""F3, Chapter 9, fig:fit-line-to-residual. The silver electrode: a perfect line, and what it leaves over in millivolts."""

from _f3_09 import REST, VOLT, VOLT_E, VOLT_T, dots, drops, frame, near, straight

from chb.figlib import FULL, figure

MILLI = [1000 * d for d in VOLT.d]
assert near(MILLI[0], -3.8, 1) and near(MILLI[-1], -3.2, 1) and near(max(MILLI), 2.1, 1)


@figure("f3-09-line-to-residual", size=(FULL, 2.6), panels=2, cols=2, kind="graph",
        alt="Left: seventeen voltages of a silver electrode fall with the temperature from 0.2365 volts at 0 degrees to 0.165 at "
            "95 degrees, close to a straight line. Right: the residuals in millivolts form a smooth bow, from -3.8 at "
            "0 degrees up to 2.1 near 45 degrees and down to -3.2 at 95 degrees.")
def line_to_residual(c, r):
    f = frame(c, (0, 100), (0.16, 0.24), (0, 0, 5.8, 4.4), x="t", y=r"E^\circ", xunit="°C", yunit="V", xticks=(0, 20, 40, 60, 80, 100),
              yticks=(0.16, 0.18, 0.20, 0.22, 0.24))
    straight(f, VOLT.a, VOLT.b, 0, 99)
    dots(f, VOLT_T, VOLT_E, r=2.0)
    c.caption = "points and line"
    g = frame(r, (0, 100), (-5, 3), (0, 0, 5.8, 4.4), x="t", y="d", xunit="°C", yunit="mV", xticks=(0, 20, 40, 60, 80, 100),
              yticks=(-4, -2, 0, 2), xat=-5)
    r.segment(g(0, 0), g(100, 0), width=0.8)
    drops(g, VOLT_T, MILLI, 0, 0, width=0.7)
    dots(g, VOLT_T, MILLI, color=REST, r=2.0)
    r.caption = "what is left"
