"""P2, Chapter 4, fig:why-lab-four-salts. The simulated change of the temperature, three runs for each powder."""

from _p2_04 import SURR, WATER
from _p2_04_lab import DT, MEAN, POWDERS

from chb.figlib import FULL, figure, tint

ORDER = ("Dry", "NaCl", "Epsom", "Baking", "Crystals")
assert all((MEAN[k] > 0) == (k == "Dry") for k in ORDER)


@figure("p2-04-lab-four-salts", size=(FULL, 2.5), aspect="equal", kind="graph",
        alt="Five rows of three dots each on a scale of the change of the temperature from minus 5 to plus 6 kelvin, simulated. Dry "
            "washing soda is near plus 5.3. Table salt is near minus 1.3, Epsom salt near minus 1.4, baking soda near minus 2.8 and "
            "crystals of washing soda near minus 4.5.")
def lab_four_salts(c):
    x0, unit, step = 9.4, 0.75, 0.8
    low = -step * (len(ORDER) - 1) - 0.55
    for t in range(-5, 7):
        c.segment((x0 + unit * t, low), (x0 + unit * t, 0.45), color="light" if t else "ink", width=0.6 if t else 0.9)
        c.text((x0 + unit * t, low - 0.05), f"{'+' if t > 0 else '−' if t < 0 else ''}{abs(t)}", pos="below", size="small")
    for i, k in enumerate(ORDER):
        y, colour = -step * i, SURR if MEAN[k] > 0 else WATER
        c.text((0, y), POWDERS[k].name, pos="right", gap=0)
        c.segment((x0, y), (x0 + unit * MEAN[k], y), color=tint(colour, 0.55), width=5)
        for j, dt in enumerate(DT[k]):
            c.point((x0 + unit * dt, y + 0.17 * (j - 1)), size=3.4, color=colour)
    c.text((x0 - 2, 0.85), "colder", color=WATER)
    c.text((x0 + 2.2, 0.85), "warmer", color=SURR)
    c.text((x0 + 0.4, low - 1.0), "change of the temperature in K, simulated", pos="center")
