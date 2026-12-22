"""P1, Chapter 2, fig:mol-battery-circuit. The same set-up as a circuit: one loop, so one number for all its parts."""

from _p1_02 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-02-battery-circuit", size=(FULL, 1.75), kind="apparatus",
        alt="A circuit in one loop: a battery, a meter, the positive pencil, the water, and the negative pencil. Arrows "
            "show electrons that leave the negative pole, go through the wire to the negative pencil, and come back "
            "from the positive pencil through the meter to the positive pole.")
def battery_circuit(c):
    ph.battery(c, (1.6, 2.6), (4.6, 2.6), cells=3)
    ph.meter(c, (4.6, 2.6), (8.0, 2.6), "A", r=0.36)
    ph.wire(c, [(8.0, 2.6), (8.0, 0.9)])
    ph.wire(c, [(1.6, 2.6), (1.6, 0.9)])
    c.rounded_rect(0.9, -0.55, 8.7, 0.55, 0.12, width=1.0, fill=tint("accent", 0.86))
    for x in (1.6, 8.0):
        c.segment((x, 0.95), (x, -0.25), width=4.2, color="muted")
    for p, q in (((1.25, 2.3), (1.25, 1.3)), ((8.35, 1.3), (8.35, 2.3))):
        c.arrow(p, q, color=MARK, width=1.3)
    c.text((1.2, 1.85), "electrons go in", pos="left", color=MARK)
    c.text((8.4, 1.85), "electrons go out", pos="right", color=MARK)
    c.text((4.8, 0.0), "water: here ions carry the charge")
    c.text((0.9, 0.0), "makes hydrogen", pos="left")
    c.text((8.7, 0.0), "makes oxygen", pos="right")
    c.text((3.1, 2.95), "battery", pos="above")
    c.text((6.3, 2.95), "meter", pos="above")
