"""T1, Chapter 8, Section 4. Both ways through the valve on the picture of steam, with the enthalpy across and the temperature up."""

from _t1 import ENERGY, page, tint, words
from _t1_08 import MASS, dot, plot
from _t1_numbers import STEAM

from chb.figlib import BACK, FULL, figure

H = 2.9
T = [t for t in STEAM if t <= 200]
LOW, HIGH = {t: STEAM[t][1] for t in T}, {t: STEAM[t][1] + STEAM[t][2] for t in T}
X = (LOW[180] - LOW[100]) / STEAM[100][2]
HOT = 100 + (HIGH[180] - HIGH[100]) / 2.0
assert f"{X:.2f}" == "0.15" and abs(HOT - 150) < 1.5
H2 = HIGH[180]


@figure("t1-08-valve-on-the-steam-picture", size=(FULL, H), kind="graph",
        alt="A graph with the enthalpy across and the temperature up. A left edge is the boiling water, a right edge the dry steam, and between them lie mixtures. Water of 180 degrees Celsius with 763 kilojoules for one kilogram goes straight down to 100 degrees and lands between the edges, with 15 percent steam. Steam of 180 degrees with 2777 goes straight down to 150 degrees and lands to the right of the right edge.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.25, 12.4, 5.9), (0, 3200), (0, 210), range(0, 3001, 500), (0, 50, 100, 150, 200), "Enthalpy, kJ/kg", "Temperature, °C")
    left, right = [at(LOW[t], t) for t in T], [at(HIGH[t], t) for t in T]
    c.path([*left, *reversed(right)], closed=True, color=None, fill=tint(MASS, 0.88), layer=BACK)
    c.path(left, color=MASS, width=1.8)
    c.path(right, color=ENERGY, width=1.8)
    c.segment(at(LOW[100], 100), at(HIGH[100], 100), color="mutedtext", width=0.8, dash="dashed")
    words(c, *at(1720, 108), "at the pressure of the air: 100 °C", colour="mutedtext")
    for h, a, b, colour in ((LOW[180], 180, 100, MASS), (H2, 180, 150, ENERGY)):
        p, q = at(h, a), at(h, b)
        c.arrow((p[0], p[1] - 0.08), (q[0], q[1] + 0.08), width=1.8)
        dot(c, p, colour)
        dot(c, q, colour, fill="white")
    words(c, at(LOW[180], 0)[0] + 0.2, at(0, 180)[1], "water of 180 °C", pos="right", colour=MASS)
    words(c, at(LOW[180], 0)[0] + 0.15, at(0, 78)[1], ["15 percent steam,", "the rest is water of 100 °C"], pos="right")
    words(c, at(H2, 0)[0] - 0.2, at(0, 180)[1], "steam of 180 °C", pos="left", colour=ENERGY)
    words(c, at(H2, 0)[0] + 0.12, at(0, 141)[1], ["dry steam", "of 150 °C"], pos="right")
    words(c, *at(1500, 40), "mixtures of water and steam", colour="mutedtext")
    words(c, *at(275, 150), ["boiling", "water"], colour=MASS)
