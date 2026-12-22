"""F2, Chapter 8, fig:dis-lab-window-still. The bowl with its cold lid, and a computed guess of what it brings over.

The model: 200 g of blue water in a bowl of 0.031 m2, a gap of 5 cm, a room at 21 degrees. Vapour is carried by free convection between the warm water below and the
colder lid above, and heat comes from the room through the walls of the bowl and the lid. The ice keeps the lid cold until it has melted. All numbers are rough.
"""

import math

from _f2_08 import DYE, STEEL, WATER, note, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch  # noqa: F401
from chb.figlib import physics as ph

COLOURS = "real"
ROOM, AREA, GAP = 21.0, 0.031, 0.05
LOADS = (24.0, 29.0, 34.0)          # hours after the start at which ice goes into the lid


def vapour(t):
    """Water in saturated air, in g/m3 (formula of Magnus)."""
    return 610.94 * math.exp(17.625 * t / (t + 243.04)) * 18.015 / 8.314 / (t + 273.15)


def run(loads=LOADS, end=36.0, dt=10.0):
    bowl, lid, ice, got, out = ROOM, ROOM, 0.0, 0.0, []
    for k in range(int(end * 3600 / dt) + 1):
        t = k * dt / 3600
        if any(abs(t - x) < dt / 7200 for x in loads):
            ice, lid = 160.0, 8.0
        full = t >= loads[0] if loads else False
        c_lid = 270 + (4.18 * 250 if full else 0)
        d = max(bowl - lid, 0)
        nu = max(1.0, 0.061 * (9.81 / 294 * d * GAP**3 / 3.15e-10) ** (1 / 3))
        flow = max(0.0, AREA * 2.5e-5 / GAP * nu * (0.97 * vapour(bowl) - vapour(lid)))
        down = AREA * d * (0.026 / GAP * nu + 5) + flow * 2450
        melt = 8.0 * lid if ice > 0 else 0.0
        ice = max(0.0, ice - dt * melt / 334)
        lid += dt * (down + 9 * AREA * 1.6 * (ROOM - lid) - melt) / c_lid
        bowl += dt * (9 * AREA * 1.5 * (ROOM - bowl) - down) / (200 * 4.18 + 270)
        got += flow * dt
        if k % 60 == 0:
            out.append((t, got))
    return out


CURVE = run()
AT = {h: min(CURVE, key=lambda p: abs(p[0] - h))[1] for h in (23.9, 28.9, 36.0)}
assert AT[23.9] < 0.05 and 1.6 < AT[28.9] < 2 and 5.5 < AT[36.0] < 6.2, AT


@figure("f2-08-lab-window-still", size=(FULL, 2.5), panels=2, share=False, kind="apparatus",
        alt="Left, a cut through a wide bowl with blue water. A white cup stands in the middle and holds a little clear water. A smaller round bowl with ice lies on top as a lid, and a drop falls from its lowest "
            "point into the cup. Right, a graph over 36 hours: the line stays at zero on the first day and then climbs in three steps of about 2 grams to about 6 grams.")
def lab(a, b):
    a.view(-8.0, 9.0, -0.9, 8.2)
    a.caption = "a still without a flame"
    wall = tint(STEEL, 0.35)
    # the blue water, then the bowl
    a.path([(-4.1, 0.5), (4.1, 0.5), (4.75, 1.7), (-4.75, 1.7)], closed=True, color=None, fill=tint(DYE, 0.45))
    a.segment((-4.75, 1.7), (4.75, 1.7), color="muted", width=0.8)
    a.path([(-6.1, 4.8), (-5.4, 2.4), (-4.2, 0.45), (4.2, 0.45), (5.4, 2.4), (6.1, 4.8), (6.5, 4.8), (5.8, 2.2), (4.5, 0), (-4.5, 0), (-5.8, 2.2), (-6.5, 4.8)], closed=True, color="ink", fill=wall, width=0.8)
    # the cup
    a.path([(-1.05, 0.7), (1.05, 0.7), (1.12, 1.15), (-1.12, 1.15)], closed=True, color=None, fill=tint(WATER, 0.8))
    a.path([(-1.35, 2.6), (-1.05, 0.7), (1.05, 0.7), (1.35, 2.6), (1.65, 2.6), (1.35, 0.46), (-1.35, 0.46), (-1.65, 2.6)], closed=True, color="ink", fill="white", width=0.8)
    # the lid with its ice
    lid = [(-7.0 + 14.0 * k / 40, 3.45 + 1.8 * (abs(-1 + 2 * k / 40)) ** 2.2) for k in range(41)]
    inner = [(0.94 * x, y + 0.38) for x, y in lid]
    pool = [p for p in inner if p[1] <= 4.75]
    a.path(pool, closed=True, color=None, fill=tint(WATER, 0.75))
    for x, y, s in ((-2.3, 4.3, 0.2), (-0.9, 4.1, -0.2), (0.6, 4.05, 0.15), (2.0, 4.25, -0.1), (-1.4, 5.0, 0.1), (0.1, 4.95, 0.3), (1.4, 5.0, -0.2)):
        a.path([(x, y), (x + 1.0, y + s), (x + 1.0 - s, y + 0.8 + s), (x - s, y + 0.8)], closed=True, color=STEEL, fill="white", width=0.8)
    a.path(lid + inner[::-1], closed=True, color="ink", fill=wall, width=0.8)
    a.circle((0, 3.32), 0.15, fill=tint(WATER, 0.35), color=WATER)
    a.circle((0, 2.3), 0.15, fill=tint(WATER, 0.35), color=WATER)
    for x in (-3.6, 3.6):
        a.arrow((x, 1.9), (x, 3.2), color="muted")
    note(a, (3.6, 6.9), "ice, second day", (1.9, 5.2))
    note(a, (-7.6, 6.9), "lid", (-6.2, 5.0))
    note(a, (-7.8, -0.6), "blue salt water", (-3.0, 1.0))
    note(a, (2.2, -0.6), "white cup", (1.45, 1.1))
    f = ph.Frame(b, (0, 38), (0, 8), box=(0, 0, 6.2, 4.4))
    f.axes("", "", "", "", xticks=(0, 12, 24, 36), yticks=(0, 2, 4, 6), xticklabels=("0", "12", "24", "36"), yticklabels=("0", "2", "4", "6"))
    b.path([f(t, g) for t, g in CURVE], color="series1", width=1.6)
    for h in LOADS:
        b.arrow(f(h, 0) + (0, 0.95), f(h, 0) + (0, 0.15), color="muted")
    b.text(f(0, 8) + (0.15, 0.2), "in the cup and under the lid, g", pos="right")
    b.text(f(38, 0) + (0, -0.75), "hours", pos="left")
    b.text(f(11, 0.45), "no ice", pos="above", color="muted")
    b.text(f(26.5, 0) + (0, 0.35), "ice", pos="above", color="muted")
    b.caption = "a computed guess"
