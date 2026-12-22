"""F2, Chapter 6, fig:bat-find-the-faults. An apparatus with five faults, for exr:bat-find-the-faults: a stopper, the water the wrong way round, no clamp at the condenser,
a probe outside the bath, and a bath that is higher than the liquid. The drawing does not name them."""

from _f2_05 import stopper
from _f2_06 import HOT, OIL, WATER_IN, bar, condenser, dish, heater_plate, hung, jack, probe, rack

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-find-the-reflux-fault", size=(FULL * 0.7, 3.6), kind="apparatus",
        alt="A flask with a condenser over a bath on a plate and a lifting table. A brown stopper is in the open end of the condenser. The arrow of the cooling water goes in at the upper arm and comes out at the lower one. "
            "There is one clamp, at the neck of the flask. The probe hangs beside the dish in the air. The bath reaches far above the level of the liquid in the flask.")
def faults(c):
    c.view(-13, 16, -1.0, 36.6)
    jack(c, 1.0, 0, 4.4, w=10)
    heater_plate(c, 1.0, 7.0, w=12, h=2.6, on=True)
    dish(c, 1.0, 7.0, r=5.6, h=7.4, level=6.6, line=OIL)
    p = hung(c, (1.0, 8.0), 250, 60, neck=3.6, vapour=HOT)
    mouth = float(p.port("mouth")[1])
    k = condenser(c, (1.0, mouth), length=13.0, full=0.18, height=0.72, side=1)
    stopper(c, (k["top"][0], k["top"][1] - 0.6), r=0.55)
    bar(c, (1.0, 8.6), w=2.4)
    probe(c, (8.6, 9.6), (10.2, 15.0), (7.0, 5.6))
    rack(c, -8.4, 0, 35.0, holds=[(0.0, mouth - 2.0)], foot=(-1.6, 11.0))
    for s, inward in (("out", True), ("in", False)):
        x0, y0 = k[s]
        pts = [(x0 + 3.4, y0), (x0 + 0.2, y0)]
        c.path(pts if inward else pts[::-1], arrow="->", width=1.8, color=WATER_IN)
        c.text((x0 + 3.8, y0), "water in" if inward else "water out", pos="right", gap=0, size="small", color=WATER_IN)
