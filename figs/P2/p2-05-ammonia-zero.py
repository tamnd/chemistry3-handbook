"""P2, Chapter 5, fig:far-ammonia-zero. The standard Gibbs energy of the ammonia reaction against the temperature, from the table."""

from _p2_05 import AMMONIA, BACKWARD, T0, ZERO_C, of

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

H, G = of("dfH", AMMONIA), of("dfG", AMMONIA)
S = (H - G) / T0                                       # kJ/(mol K), taken as constant


def gibbs(d):
    return H - (ZERO_C + d) * S


ZERO = H / S - ZERO_C
assert f"{H:.2f} {G:.2f} {ZERO:.0f} {gibbs(450):.0f}" == "-92.22 -32.90 190 52"


@figure("p2-05-ammonia-zero", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="The standard Gibbs energy of the ammonia reaction against the temperature from 0 to 600 degrees Celsius. A straight line "
            "climbs from minus 33 kilojoules per mole at 25 degrees through zero at about 190 degrees to plus 52 at 450 degrees.")
def ammonia_zero(c):
    pl.plot_frame(c, 0, 600, -50, 100, x="", y="", xticks=(0, 100, 200, 300, 400, 500, 600), yticks=(-50, -25, 0, 25, 50, 75, 100))
    c.label((0, 100), r"\Delta G^\circ,\ \mathrm{kJ/mol}", pos="above right", gap=8)
    c.text((300, -50), "temperature, °C", pos="below", gap=18)
    c.segment((0, 0), (600, 0), color="ink", width=0.9)
    c.segment((0, gibbs(0)), (ZERO, 0), color="accent", width=1.6)
    c.segment((ZERO, 0), (600, gibbs(600)), color=BACKWARD, width=1.6)
    for d, w in ((25, "25 °C: −33"), (450, "450 °C: +52")):
        c.point((d, gibbs(d)), r=2.8, color="accent" if d == 25 else BACKWARD)
        c.text((d, gibbs(d)), w, pos="below right", gap=5)
    c.point((ZERO, 0), r=2.8)
    c.label((ZERO, 0), "K = 1", pos="below right", gap=4)
    c.label((20, 20), "K > 1", pos="right", gap=0, color="accent")
    c.label((330, 75), "K < 1", pos="right", gap=0, color=BACKWARD)
