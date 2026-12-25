"""P6, Chapter 8, fig:qui-check-hundredth. All tones on two scales of powers of ten."""

from _p6_08 import FULL, THREE_R, WAY, all_tones, line_of, logs, page

from chb.figlib import figure


@figure("p6-08-check-one-hundredth", size=(FULL, 3.0), kind="graph",
        alt="T divided by the Debye temperature from 0.01 to 2 and the heat from 0.001 to 100, both by powers of ten. The curve is a straight"
        " line at the left and bends flat above 0.2.")
def f(c):
    page(c, FULL, 3.0)
    at, g = logs(c, (1.6, 1.4, 12.7, 6.8), -2, 0.3, -3, 2, (0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2), "$T/\\theta_\\mathrm{D}$", "heat in J/(K mol)")
    line_of(c, at, lambda t: THREE_R * all_tones(t), 0.01, 2, WAY, width=2.2)
