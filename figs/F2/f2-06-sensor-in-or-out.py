"""F2, Chapter 6, fig:bat-sensor-in-or-out. The probe in the bath, in the flask, and in the air."""

from _f2_06 import HOT, OIL, cross, dish, good, heater_plate, hung, probe

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-sensor-in-or-out", size=(FULL, 2.5), panels=3, kind="drawing",
        alt="Three times the same plate with a bath and a flask. In the first the probe is in the bath, and the bath is held at its temperature. In the second it is in "
            "the liquid of the flask, and the flask is held. In the third it hangs in the air beside the dish: the plate heats on and on, and the bath smokes.")
def sensor(a, b, d):
    for c, cap in ((a, "in the bath"), (b, "in the flask"), (d, "in the air")):
        c.view(-8.6, 9.4, -4.2, 13.5)
        c.caption = cap
        heater_plate(c, 0, 0, w=13, h=2.6, on=c is d)
        dish(c, 0, 0, r=5.6, h=5.0, level=4.0, line=OIL if c is not d else HOT)
        hung(c, (0, 0.8), 100, 45, neck=3.4)
    probe(a, (4.4, 1.3), (6.4, 8.6), (6.5, -1.4))
    probe(b, (0, 1.9), (6.4, 10.4), (6.5, -1.4))
    probe(d, (7.4, 3.2), (8.4, 7.4), (6.5, -1.4))
    for x in (-3.6, 3.2):
        d.path([(x, 4.6), (x + 0.6, 5.9), (x - 0.5, 7.2), (x + 0.4, 8.6)], smooth=True, width=1.2, color="muted")
    good(a, (-6.2, 11.6))
    good(b, (-6.2, 11.6))
    cross(d, (-6.2, 11.6))
    a.text((0, -3.5), "holds the bath", gap=0, size="small")
    b.text((0, -3.5), "holds the liquid", gap=0, size="small")
    d.text((0, -3.5), "never stops", gap=0, size="small", color=HOT)
