"""T1, Chapter 8, Section 3. The table of steam as a picture: the enthalpy of the liquid, of the steam, and the gap between them."""

from _t1 import ENERGY, page, words
from _t1_08 import GREY, MASS, dot, plot
from _t1_numbers import STEAM

from chb.figlib import FULL, figure

H = 2.9
T = [t for t in STEAM if t <= 180]


@figure("t1-08-table-of-steam-as-a-picture", size=(FULL, H), kind="graph",
        alt="Enthalpy against temperature from 10 to 180 degrees Celsius. The lower line, for the liquid, climbs steadily from 42 to 763 kilojoules for one kilogram. The upper line, for the steam, climbs only from 2519 to 2777. The gap between them is the latent heat: 2454 at 20 degrees, 2257 at 100 degrees and 2014 at 180 degrees.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.25, 11.0, 6.1), (0, 190), (0, 3000), range(0, 181, 20), range(0, 3001, 500), "Temperature, °C", "Enthalpy $h$, kJ/kg")
    low, high = [at(t, STEAM[t][1]) for t in T], [at(t, STEAM[t][1] + STEAM[t][2]) for t in T]
    c.path(low, color=MASS, width=1.8)
    c.path(high, color=ENERGY, width=1.8)
    for p in (*low, *high):
        c.circle(p, 0.045, color="ink", width=0.5, fill="ink")
    for t in (20, 100, 180):
        p, q = at(t, STEAM[t][1]), at(t, STEAM[t][1] + STEAM[t][2])
        c.arrow((p[0], p[1] + 0.08), (q[0], q[1] - 0.08), color=GREY, width=0.9, both=True)
        words(c, p[0] + (0.08 if t < 180 else -0.08), (p[1] + q[1]) / 2, f"{STEAM[t][2] + 0.01:.0f}", pos="right" if t < 180 else "left", colour=GREY)
    words(c, *at(60, 1450), "latent heat", colour=GREY)
    words(c, at(182, 0)[0], high[-1][1], ["dry", "steam"], pos="right", colour=ENERGY)
    words(c, at(182, 0)[0], low[-1][1], ["boiling", "water"], pos="right", colour=MASS)
    assert dot
