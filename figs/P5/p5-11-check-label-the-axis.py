"""P5, Chapter 11, fig:pes-check-axis. Two lines of argon on an axis that has no name."""

from _p5 import LOST, STRUT, page, says
from _p5_11 import PHOTON, Axis, bars

from chb.figlib import FULL, figure


@figure("p5-11-check-label-the-axis", size=(FULL, 1.75), kind="spectrum",
        alt="An axis from 5 to 6 without a name. A lower line stands at 5.28 and a line twice as tall at 5.46.")
def lines(c):
    page(c, FULL, 1.75)
    ax = Axis(c, 1.2, 12.2, 1.2, 5.0, 6.0, [5 + k / 5 for k in range(6)], 1)
    bars(c, ax, [(PHOTON - 15.76, 1.0), (PHOTON - 15.94, 0.5)], 2.5, width=2.4)
    c.text((ax(5.46), 3.98), STRUT + "5.46", color=LOST)
    c.text((ax(5.28), 2.73), STRUT + "5.28", color=LOST)
    c.text((6.7, 0.4), STRUT + "What stands on this axis?")
    says(c, 13.2, 4.1, "calculated places, drawn heights")
