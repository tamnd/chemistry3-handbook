"""P7, Chapter 10, fig:duk-ruler-on-a-duck. What is measured, and from which line, on the TEMPO curve."""

import math

from _p7 import STRUT, page
from _p7_01 import rows
from _p7_10 import names, split, spot, tempo, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

THERE, BACK_WAY = split(tempo())
PEAKS = next(r for r in rows("tempo-voltammogram", "peaks") if r["scan"] == "2")     # from the whole file, the curve here has fewer points
TOP, LOW = ((float(PEAKS[f"E_{w}_V"]), float(PEAKS[f"I_{w}_uA"])) for w in ("there", "back"))
TURN = THERE[-1][0]
assert (round(TOP[0], 3), round(LOW[0], 3), round(TOP[1], 1), round(LOW[1], 1)) == (0.621, 0.549, 52.2, -42.3)

# the tail falls like one over the root of the time: 1/I^2 is a straight line in E on the last part of the way there
TAIL = [(e, 1 / i**2) for e, i in THERE if 0.78 <= e <= 0.93]
MX, MY = sum(p[0] for p in TAIL) / len(TAIL), sum(p[1] for p in TAIL) / len(TAIL)
SLOPE = sum((p[0] - MX) * (p[1] - MY) for p in TAIL) / sum((p[0] - MX) ** 2 for p in TAIL)


def tail(e):
    """The current of the tail when the scan has gone on beyond the turn as far as e lies before it."""
    return 1 / math.sqrt(MY + SLOPE * (2 * TURN - e - MX))


BEFORE = [p for p in THERE if 0.36 <= p[0] <= 0.42]
BASE = sum(p[1] for p in BEFORE) / len(BEFORE)


@figure("p7-10-ruler-on-a-duck", size=(FULL, 3.4), kind="graph",
        alt="The measured duck of the opening, now with axes: the potential from 0.2 to 1.0 volt and the current in microamperes. A dashed line goes on from the flat part before the first peak, and an arrow measures the first "
            "peak from it. The tail of the first peak goes on, dashed, along the way back, and a second arrow measures the second peak from this tail. Three marks: 0.549, 0.585 and 0.621 volt.")
def ruler(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0.15, 1.0), (-55, 60), box=(1.35, 1.25, 12.6, 7.6))
    f.axes("", "", "", "", xticks=(0.2, 0.4, 0.6, 0.8, 1), yticks=(-40, -20, 0, 20, 40, 60), over=0.12)
    names(c, f, "potential, V", "current, µA", down=0.85, up=0.2)
    zero(c, f)
    for part in (THERE, BACK_WAY):
        f.curve(([p[0] for p in part], [p[1] for p in part]), color="accent", width=2.3)
    c.segment(f(0.36, BASE), f(0.68, BASE), color="ink", width=1.2, dash="dashed")
    c.arrow(f(TOP[0], BASE), f(TOP[0], TOP[1] - 0.8), color="ink", width=1.1, both=True)
    es = [TURN - 0.01 * k for k in range(1, 45)]
    f.curve((es, [tail(e) for e in es]), color="ink", width=1.2, dash="dashed")
    c.arrow(f(LOW[0], tail(LOW[0])), f(LOW[0], LOW[1] + 0.8), color="ink", width=1.1, both=True)
    for x, y in (TOP, LOW):
        spot(c, f, x, y)
    c.text(f(*TOP), STRUT + "0.621 V", pos=45, gap=5)
    c.text(f(*LOW), STRUT + "0.549 V", pos=225, gap=5)
    m = (TOP[0] + LOW[0]) / 2
    c.segment(f(m, -53), f(m, 56), color="muted", width=0.9, dash="dotted")
    c.text(f(m, -49), STRUT + "middle, 0.585 V", pos="right", gap=5)
    c.text(f(0.625, 31), STRUT + "first", pos="right", gap=4)
    c.text(f(0.547, -11), STRUT + "second", pos="left", gap=4)
