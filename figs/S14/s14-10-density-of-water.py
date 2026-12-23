"""S14, Chapter 10, fig:ice-density-of-water. The density of water from 1 to 20 degrees Celsius."""

from _s14 import MARK, page
from _s14_10 import RHO_ICE, rows

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T, RHO = rows("F3/nist-water-density/extract/density-40.csv", ("t_C", "density_kg_m3"))
T, RHO = T[:20], RHO[:20]
assert T[0] == 1 and T[-1] == 20 and T[RHO.index(max(RHO))] == 4 and 1 - min(RHO) / max(RHO) < 0.002 and RHO_ICE < 950


@figure("s14-10-density-of-water", size=(FULL, 3.1), kind="graph",
        alt="A curve of the density of water against the temperature. It rises a little from 999.90 at 1 °C to 999.97 kg/m3 at 4 °C and then falls faster and faster, to 998.21 at "
            "20 °C.")
def density(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 21), (998, 1000.2), box=(1.9, 1.3, 12.9, 7.5))
    for t in range(0, 21, 5):
        c.segment(f(t, 998), f(t, 1000.2), color="light", width=0.8)
        c.text((f(t, 0)[0], 0.98), str(t), size="small")
    for v in (998, 998.5, 999, 999.5, 1000):
        c.segment(f(0, v), f(21, v), color="light", width=0.8)
        c.text(f(0, v), f"{v:.1f}", pos="left", size="small")
    c.path([f(0, 1000.2), f(0, 998), f(21, 998)], width=1.0)
    c.path([f(t, v) for t, v in zip(T, RHO, strict=True)], color=MARK, width=1.8, smooth=True)
    for t, v in zip(T, RHO, strict=True):
        c.circle(f(t, v), 0.075, color=MARK, fill=MARK, width=0.3)
    p = f(4, max(RHO))
    c.segment(p, f(4, 998), color=MARK, width=0.9, dash="dashed")
    c.text((p[0] + 0.15, f(4, 998.62)[1]), "densest at 4 °C", pos="right", gap=0, size="small", color=MARK)
    c.text((7.4, 0.4), "temperature in °C", size="small")
    c.text((0.3, 7.65), r"density in kg/m$^3$", pos="right", gap=0, size="small")
