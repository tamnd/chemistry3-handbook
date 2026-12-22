"""F2, Chapter 11, fig:air-trap. A cold trap in section, and a scale with the boiling points of oxygen and nitrogen (NIST) and dry ice."""

import random

from _f2_11 import GOOD, HOT, NITROGEN, OXYGEN
from _f2_11_line import FILL, GLASS, dewar, pipe, trap

from chb.figlib import FULL, figure, tint

T_OXYGEN, T_NITROGEN, T_DRY_ICE = 90.19 - 273.15, 77.36 - 273.15, -78.5
assert round(T_OXYGEN) == -183 and round(T_NITROGEN) == -196
assert round(T_OXYGEN - T_NITROGEN) == 13


def h(t):
    return 0.55 + 5.3 * (t + 200) / 230


@figure("f2-11-cold-trap", size=(FULL, 2.6), kind="drawing",
        alt="(a) A closed glass tube stands in a vessel of liquid nitrogen. Vapour comes down an inner tube, green dots of solvent sit as a crust on the cold wall, and a clean arrow goes on to the pump. "
            "(b) A scale of temperature with a room at 20 degrees, dry ice at minus 78, oxygen becomes liquid at minus 183, and liquid nitrogen at minus 196.")
def cold(c):
    c.view(0, 13.4, 0, 6.57)
    c.text((0.1, 6.25), "(a)", pos="right", gap=0, color="mutedtext")
    c.text((7.7, 6.25), "(b)", pos="right", gap=0, color="mutedtext")
    x, w = 3.4, 0.62
    dewar(c, x, 0.3, w=1.15, h=3.5, level=3.05)
    rng = random.Random(4)

    def crust():
        for k in range(46):
            side = -1 if k % 2 else 1
            c.circle((x + side * (w - 0.1 - 0.06 * rng.random()), 1.35 + 2.0 * (k // 2) / 23 + 0.05 * rng.random()), 0.075, fill=GOOD, color=None)

    trap(c, x, 0.75, 4.9, s=1.72, inside=crust, tube=False)
    pipe(c, [(0.9, 5.75), (x, 5.75), (x, 2.0)], fill="white", w=9.0)
    pipe(c, [(x + w, 4.6), (6.1, 4.6)], fill=FILL["vacuum"], w=9.0)
    for p in ((1.2, 5.75), (1.7, 5.79), (2.2, 5.72), (2.8, 5.78), (x + 0.03, 5.3), (x - 0.03, 4.7), (x + 0.03, 4.1), (x, 3.4), (x + 0.02, 2.7)):
        c.circle(p, 0.075, fill=GOOD, color=None)
    c.segment((4.5, 4.6), (5.8, 4.6), color="ink", width=1.0, arrow="->")
    c.text((0.9, 5.25), "from the flask", pos="right", gap=0, size="small")
    c.text((4.6, 5.05), "to the pump", pos="right", gap=0, size="small")
    c.text((4.75, 1.2), r"liquid nitrogen", pos="right", gap=0, color=NITROGEN, size="small")
    c.segment((4.7, 1.2), (4.25, 1.3), color="muted", width=0.7)
    c.text((1.95, 2.6), "frozen", pos="left", gap=0, color=GOOD, size="small")
    c.text((1.95, 2.18), "vapour", pos="left", gap=0, color=GOOD, size="small")
    c.segment((2.0, 2.4), (2.86, 2.4), color=GOOD, width=0.7)
    # the scale
    q = 9.2
    c.polygon([(q - 0.17, h(T_NITROGEN)), (q + 0.17, h(T_NITROGEN)), (q + 0.17, h(T_OXYGEN)), (q - 0.17, h(T_OXYGEN))], fill=tint(OXYGEN, 0.25), color=None)
    c.path([(q - 0.17, h(-205)), (q + 0.17, h(-205)), (q + 0.17, h(30)), (q - 0.17, h(30))], closed=True, color=GLASS, width=1.2)
    for t, colour, words, dy in ((20, HOT, "a warm room", 0), (T_DRY_ICE, GOOD, "dry ice", 0), (T_OXYGEN, OXYGEN, "oxygen becomes liquid", 0.17), (T_NITROGEN, NITROGEN, "liquid nitrogen", -0.17)):
        c.segment((q - 0.3, h(t)), (q + 0.3, h(t)), color=colour, width=1.6)
        c.text((q - 0.42, h(t) + dy), f"−{abs(round(t + 0.01))} °C" if t < 0 else f"{t} °C", pos="left", gap=0, color=colour)
        c.text((q + 0.45, h(t) + dy), words, pos="right", gap=0, color=colour)
