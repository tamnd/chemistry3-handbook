"""P7, Chapter 11, fig:imp-three-exchange-currents. Three half circles on one scale."""

from _p7 import page
from _p7_11 import LIQUID, STEP, STRUT, computed, impedance, plane, say, sweep, top, trace

from chb.figlib import FULL, figure

CASES = (0.25, 0.5, 1.0)                               # mA/cm^2
assert [round(STEP / j, 1) for j in CASES] == [102.8, 51.4, 25.7] and [round(top(STEP / j), 0) for j in CASES] == [77, 155, 310]


@figure("p7-11-three-exchange-currents", size=(FULL, 3.0), kind="graph",
        alt="Three half circles on one scale that begin at the same point, 5 ohm square centimetres. For 1.0 milliampere per square centimetre the arc is 26 wide with its top at 310 hertz, "
            "for 0.5 it is 51 wide with its top at 155 hertz, and for 0.25 it is 103 wide with its top at 77 hertz.")
def three(c):
    page(c, FULL, 3.0)
    f = plane(c, 1.6, 1.2, 0.1, (0, 114), (0, 56), range(0, 101, 20), (0, 20, 40))
    for j in CASES:
        r = STEP / j
        trace(c, f, [impedance(nu, step=r) for nu in sweep(1e6, 0.02, 400)], width=1.5)
        z = impedance(top(r), step=r)
        computed(c, f, z, r=0.09)
        say(c, f(z.real, -z.imag), f"{top(r):.0f} Hz", pos="above", gap=5)
        x, y = {0.25: (LIQUID + r / 2, 39), 0.5: (37.5, 15), 1.0: (LIQUID + r / 2, 6)}[j]
        c.text(f(x, y), STRUT + (f"{j:.2f}" if j == 0.25 else f"{j:.1f}") + " mA/cm²")
