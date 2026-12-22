"""P1, Chapter 3, fig:lim-rocket-tanks. The masses in the tank of the Space Shuttle, and what the recipe uses.

The masses are 1,359,142 lb of oxygen and 226,237 lb of hydrogen, from the page "The Space Shuttle" of NASA.
"""

from _p1_03 import WATERS, molar

from chb.figlib import FULL, figure, tint

LB = 0.45359237                                                 # kg
LOAD = {"H2": 226_237 * LB / 1000, "O2": 1_359_142 * LB / 1000}                     # t
LEFT = WATERS[0]
RUNS = min(LOAD[s] / molar(s) / n for s, n in LEFT.items())
USED = {s: n * RUNS * molar(s) for s, n in LEFT.items()}
assert {s: round(v, 1) for s, v in LOAD.items()} == {"H2": 102.6, "O2": 616.5}
assert {s: round(v, 1) for s, v in USED.items()} == {"H2": 77.7, "O2": 616.5}
HYDROGEN, OXYGEN = "#475569", "#BE123C"

ALT = ("Two bars. Oxygen: 616 t, all of it used. Hydrogen: 103 t, of which 78 t can burn and 25 t are left over.")


@figure("p1-03-rocket-tanks", size=(FULL, 1.45), alt=ALT, kind="graph")
def rocket_tanks(c):
    k = 10.3 / LOAD["O2"]
    for y, s, name, colour in ((1.3, "O2", "oxygen", OXYGEN), (0, "H2", "hydrogen", HYDROGEN)):
        c.text((0, y + 0.4), name, pos="right", gap=0)
        x, w, left = 2.2, k * USED[s], k * (LOAD[s] - USED[s])
        c.path([(x, y), (x + w, y), (x + w, y + 0.8), (x, y + 0.8)], closed=True, color=colour, width=0.9,
               fill=tint(colour, 0.5))
        c.text((x + w / 2, y + 0.4), f"{USED[s]:.0f} t")
        if left > 0.01:
            c.path([(x + w, y), (x + w + left, y), (x + w + left, y + 0.8), (x + w, y + 0.8)], closed=True, color=colour,
                   width=0.9, dash="dashed")
            c.text((x + w + left + 0.15, y + 0.4), f"{LOAD[s] - USED[s]:.0f} t left over", pos="right", gap=0)
