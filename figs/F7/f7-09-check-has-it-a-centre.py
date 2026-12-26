"""F7, Chapter 9, fig:see-centre-check. Two substances C2H2Cl2 with their places in both lights, for the check."""

from _f7 import page
from _f7_08 import ruler
from _f7_09 import seen, two_lights

from chb.figlib import FULL, figure


@figure("f7-09-check-has-it-a-centre", size=(FULL, 3.4), kind="graph",
        alt="Two pairs of lists over a ruler from 100 to 3200 per centimetre. Substance A has in the infrared 571, 697, 714, 857, 1183, 1303, 1590 and 3072, and in Raman light 173, 406, 563, 711, 876, 1179, 1587 and 3077. Substance B has in the infrared 227, 250, 828, 900, 1200 and 3090, and in Raman light 350, 763, 846, 1274, 1578 and 3073.")
def lists(c):
    page(c, FULL, 3.4)
    x = ruler(c, 0, 3500, 1.7, 12.9, 0.95, 500)
    c.label((7.3, 0.2), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")
    for k, name in enumerate(("cis-C2H2Cl2", "trans-C2H2Cl2")):
        y = 6.75 - 3.35 * k
        two_lights(c, x, y, *seen(name), ends=(1.7, 12.9), gap=0.82, lo=2.0, hi=12.9)
        c.text((0.35, y + 1.1), "AB"[k])
