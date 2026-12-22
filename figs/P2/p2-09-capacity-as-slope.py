"""P2, Chapter 9, fig:buf-capacity-as-slope. A flat curve of the pH is a large capacity."""

from _p2_09 import KA, beta, ph_of

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

C = 0.20                                         # mol/L of both partners together


def ph(cb):
    """The pH of the buffer when cb mol/L of strong base (below 0: strong acid) went into the 1:1 mixture."""
    return ph_of(C / 2 + cb, [(C, (KA,))])


POINTS = ((0.0, 0.115), (0.085, None))           # where the tangents are, in mol/L of added base
S0, S1 = beta(C, ph(0)), beta(C, ph(0.085))
assert round(S0, 3) == 0.115 and round(ph(0.085), 2) == 5.85 and round(S1, 3) == 0.032, (ph(0.085), S1)
assert abs((ph(0.001) - ph(-0.001)) / 0.002 - 1 / S0) < 0.01


@figure("p2-09-capacity-as-slope", size=(WIDE, 2.9), kind="graph", aspect="auto",
        alt="The pH of a buffer against the strong base that goes in, from minus 100 to plus 100 mmol/L. The curve is flat "
            "in the middle at pH 4.76 and steep at both ends. A tangent in the middle climbs 0.35 for 40 mmol/L, and a "
            "tangent at 85 mmol/L climbs four times as fast.")
def capacity_as_slope(c):
    pl.plot_frame(c, -100, 100, 2, 8, x="\\mathrm{strong\\ base\\ added}", y="\\mathrm{pH}", xunit="mmol/L",
                  xticks=(-100, -50, 0, 50, 100), yticks=range(2, 9))
    c.curve([(1000 * x, ph(x)) for x in (-0.1 + k / 2000 for k in range(400))], color="accent", width=1.7)
    for x, s, half in ((0.0, S0, 0.045), (0.085, S1, 0.021)):
        c.segment((1000 * (x - half), ph(x) - half / s), (1000 * (x + half), ph(x) + half / s), color="ink", width=1.0)
        c.point((1000 * x, ph(x)), color="ink", r=2.6)
    c.label((0, 4.76), "\\beta=0.115\\ \\mathrm{mol/L}", pos="above left", tick=True, gap=8)
    c.label((85, 5.85), "\\beta=0.032\\ \\mathrm{mol/L}", pos="left", tick=True, gap=8)
