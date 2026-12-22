"""F1, Chapter 5, fig:are-lab-strips. The five wide strips of the data lab under the heat capacity of ice."""

from _f1_05 import AREA, CURVE, GAP, TABLE

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-ice-strips", size=(WIDE, 2.8), kind="graph",
        alt="The heat capacity of ice from 20 to 270 kelvin with five strips of 50 kelvin. Their slanted tops join the values 2.01, "
            "11.24, 18.40, 24.52, 30.81 and 37.35 joules per kelvin and lie close under the curve.")
def ice_strips(c):
    f = ph.Frame(c, (0, 290), (0, 42), box=(0, 0, 11.6, 6.0))
    rows, wide = TABLE[:26], TABLE[:26][::5]
    c.polygon([f(20, 0), *(f(*p) for p in rows), f(270, 0)], fill=tint(GAP, 0.35), color="none", width=0)
    c.polygon([f(20, 0), *(f(*p) for p in wide), f(270, 0)], fill=tint(AREA, 0.65), color="none", width=0)
    f.axes("", "", "", "", xticks=(20, 70, 120, 170, 220, 270), yticks=(0, 10, 20, 30, 40), over=0.3)
    for t, h in wide:
        c.segment(f(t, 0), f(t, h), color=AREA, width=0.9)
    c.path([f(*p) for p in rows], color=CURVE, width=1.4)
    c.path([f(*p) for p in wide], color=AREA, width=1.0)
    for t, h in wide:
        c.point(f(t, h), color=CURVE, r=2.6)
        c.text(f(27, 1.9) if t == 20 else f(t, h), f"{h:.2f}", pos="right" if t == 20 else "above left", gap=3)
    c.text((0.1, 6.6), "heat capacity (J/K)", pos="right", gap=0)
    c.text((11.6, -1.25), "temperature (K)", pos="left", gap=0)
