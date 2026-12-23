"""S14, Chapter 10, fig:ice-data-density. Empty axes for the ten points of the data lab, with the point for 1 degree."""

from _s14 import MARK, page
from _s14_10 import rows

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T, RHO = rows("F3/nist-water-density/extract/density-40.csv", ("t_C", "density_kg_m3"))
MISSING = [1000 - v for v in RHO]
assert f"{MISSING[0]:.3f}" == "0.098" and max(MISSING[:10]) < 0.3


@figure("s14-10-data-lab-density", size=(FULL, 3.4), kind="graph",
        alt="Empty axes with a fine grid. Temperature from 0 to 10 °C to the right. Up the side what is missing to 1000 kilograms per cubic metre, with 0 at the top and 0.30 at the "
            "bottom, so that a denser water has a higher point. One point is drawn: 0.098 at 1 °C.")
def axes(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 10), (-0.30, 0), box=(1.7, 1.25, 12.9, 7.75))
    for k in range(51):
        c.segment(f(k / 5, -0.3), f(k / 5, 0), color="light", width=1.0 if k % 5 == 0 else 0.4)
        if k % 5 == 0:
            c.text((f(k / 5, 0)[0], 0.95), str(k // 5), size="small")
    for k in range(31):
        c.segment(f(0, -k / 100), f(10, -k / 100), color="light", width=1.0 if k % 5 == 0 else 0.4)
        if k % 5 == 0:
            c.text(f(0, -k / 100), f"{k / 100:.2f}", pos="left", size="small")
    c.path([f(0, 0), f(0, -0.3), f(10, -0.3)], width=1.0)
    p = f(1, -MISSING[0])
    c.circle(p, 0.11, color=MARK, fill=MARK, width=0.4)
    c.text((p[0] + 0.2, p[1] - 0.3), "1 °C, 0.098", pos="right", gap=0, size="small", color=MARK, halo=True)
    c.text((7.3, 0.38), "temperature in °C", size="small")
    c.text((0.3, 8.25), r"missing to 1000 kg/m$^3$ (0 is at the top: higher means denser)", pos="right", gap=0, size="small")
