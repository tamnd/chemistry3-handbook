"""F2, Chapter 6, fig:bat-three-stands. The three stands of exr:bat-which-clamp. The drawing does not say which one is right."""

from _f2_06 import heater_plate, hung, jack, rack

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-three-clamps-three-faults", size=(FULL, 2.6), panels=3, kind="drawing",
        alt="Three stands. A: the clamp reaches over the long side of the foot and holds the neck of a flask over a plate on a lifting table. B: the clamp reaches to the side where the foot is short, and holds a flask "
            "over nothing. C: the clamp is over the foot but holds nothing, and the flask stands on the plate.")
def stands(a, b, d):
    for c, name in ((a, "stand A"), (b, "stand B"), (d, "stand C")):
        c.view(-7.5, 9.5, -1.0, 19.4)
        c.caption = name
    rack(a, -4.4, 0, 18.4, holds=[(1.65, 14.6)], foot=(-1.4, 12.5))
    jack(a, 2.6, 0, 3.0, w=7.0)
    heater_plate(a, 2.6, 5.6, w=8.0)
    hung(a, (2.6, 6.6), 100, 45, neck=5.0, line="#3B78A8")
    rack(b, 2.6, 0, 18.4, holds=[(-3.05, 14.6)], foot=(-1.6, 6.5))
    hung(b, (-4.0, 6.6), 100, 45, neck=5.0)
    rack(d, -4.4, 0, 18.4, holds=[(1.2, 15.6)], foot=(-1.4, 12.5))
    heater_plate(d, 2.6, 2.6, w=8.0)
    hung(d, (2.6, 2.65), 100, 45, neck=5.0)
