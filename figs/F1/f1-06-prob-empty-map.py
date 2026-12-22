"""F1, Chapter 6, fig:var-prob-empty-map and its answer. A map of temperature and pressure, to draw lines of equal volume on it."""

from _f1_06 import HOLD_V, R
from _f1_06f import cylinder

from chb.figlib import FULL, WIDE, figure
from chb.figlib import physics as ph

STATES = {"1": (250, 1.0), "2": (500, 1.0), "3": (500, 2.0), "4": (250, 2.0)}
VOLUME = {k: R * t / p for k, (t, p) in STATES.items()}                            # L, one mole
assert {k: round(v, 1) for k, v in VOLUME.items()} == {"1": 20.8, "2": 41.6, "3": 20.8, "4": 10.4}


def paper(c, box):
    f = ph.Frame(c, (0, 600), (0, 3), box=box)
    f.axes("", "", "", "", xticks=(100, 200, 300, 400, 500, 600), yticks=(0.5, 1.0, 1.5, 2.0, 2.5, 3.0), grid=True)
    c.text(((box[0] + box[2]) / 2, box[1] - 0.95), "temperature (K)", pos="center")
    c.text((box[0], box[3] + 0.5), "pressure (bar)", pos="center")
    return f


@figure("f1-06-prob-empty-map", size=(WIDE, 2.6), kind="graph",
        alt="Squared paper with the temperature from 0 to 600 kelvin across and the pressure from 0 to 3 bar upward. Four points are marked: "
            "1 at 250 kelvin and 1 bar, 2 at 500 kelvin and 1 bar, 3 at 500 kelvin and 2 bar, 4 at 250 kelvin and 2 bar. Nothing else is drawn.")
def empty_map(c):
    f = paper(c, (0, 0, 8.4, 4.8))
    for k, q in STATES.items():
        c.point(f(*q), r=2.6)
        c.text(f(*q), k, pos="above right", halo=True, gap=3)


@figure("f1-06-ans-equal-volume", size=(FULL, 2.35), kind="three-views",
        alt="Left: the same map with three straight lines from the origin. The one through the points 1 and 3 belongs to 20.8 litres, the "
            "steeper one through point 4 to 10.4 litres, the flatter one through point 2 to 41.6 litres. Right: four cylinders. The "
            "gas is equally high in 1 and 3, twice as high in 2 and half as high in 4.")
def equal_volume(c):
    f = paper(c, (0, 0, 7.6, 4.8))
    for v in (10.4, 20.8, 41.6):
        t1 = min(600, 3 * v / R)
        c.segment(f(0, 0), f(t1, R * t1 / v), color=HOLD_V, width=1.6)
        c.text(f(t1, R * t1 / v), f"{v} L", pos="above" if t1 < 599 else "right", color=HOLD_V, gap=3)
    for k, q in STATES.items():
        c.point(f(*q), r=2.6)
        c.text(f(*q), k, pos="below right", halo=True, gap=2)
    for i, (k, (t, p)) in enumerate(STATES.items()):
        x = 10.9 + 2.15 * i
        cylinder(c, x, 0.9, 0.078 * VOLUME[k], w=0.75, top=3.9)
        c.text((x, 5.2), k, pos="center")
        c.text((x, 0.35), f"{t} K", pos="center", size="footnotesize")
        c.text((x, -0.3), f"{p:.0f} bar", pos="center", size="footnotesize")
