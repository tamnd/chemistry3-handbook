"""P2, Chapter 6, fig:fas-the-clock-is-a-rate-meter. The amount of vitamin C and the wait give the rate of the slow step."""

from _p2_06 import C3, VITC

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

C0 = 1000 * C3          # mmol/L
WAIT = 119.60           # s, the mean of the two clocks with the third mixture of 2019


@figure("p2-06-the-clock-is-a-rate-meter", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph of the concentration of vitamin C against time: a straight line falls from 3.263 mmol/L at the "
            "start to zero at 119.6 seconds. The height, the width and the slope of the triangle have their names.")
def rate_meter(c):
    rate = C0 / WAIT                                   # mmol/(L s)
    assert round(rate / 1000 * 1e5, 2) == 2.73
    pl.plot_frame(c, 0, 160, 0, 4, x="t", y="c", xunit="s", yunit="mmol/L", xticks=range(0, 161, 40),
                  yticks=range(5), grid=False)
    c.region([(0, 0), (WAIT, 0), (0, C0)], color=VITC)
    c.curve([(0, C0), (WAIT, 0)], color=VITC, width=1.6)
    c.path([(WAIT, 0), (155, 0)], color=VITC, width=1.6)
    c.text((4, 1.35), "vitamin C", pos="right", color=VITC)
    c.label((4, 0.9), r"c_0 = 3.263\,\mathrm{mmol/L}", pos="right")
    c.point((0, C0), color=VITC)
    c.point((WAIT, 0), color=VITC)
    c.arrow((WAIT, 1.0), (WAIT, 0.14), color="ink", width=0.5)
    c.text((WAIT, 1.0), "the glass turns blue", pos="above")
    c.label((WAIT, 1.42), rf"t_\mathrm{{s}} = {WAIT:.1f}\,\mathrm{{s}}", pos="above")
    c.text((46, 3.3), "slope: the rate of the slow step", pos="right")
    c.label((46, 2.62), r"\frac{c_0}{t_\mathrm{s}} = 2.73\times10^{-5}\,\mathrm{mol/(L\,s)}", pos="right")
    c.segment((36, C0 - rate * 36 + 0.05), (45, 2.95), color="muted", width=0.5)
