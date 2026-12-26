"""P7, Chapter 6, fig:ent-volts-to-joules. Millivolts for each kelvin and joules, on one ruler."""

from _p7 import STRUT, page
from _p7_06 import CELLS, F, say

from chb.figlib import FULL, MARK, figure

X0, X1, LOW, HIGH = 0.9, 12.6, -1.0, 0.5
assert [round(F / 1000 * z, 1) for z in (1, 2)] == [96.5, 193.0]


def at(v):
    return X0 + (X1 - X0) * (v - LOW) / (HIGH - LOW)


@figure("p7-06-volts-to-joules", size=(FULL, 2.7), kind="drawing",
        alt="Three scales below each other. The first goes from -1 to 0.5 millivolts for each kelvin. The second has the entropy for one electron, from about -96 to 48 joules, and the third for two "
            "electrons, from about -193 to 96. Four cells have marks: water at -0.85, silver chloride at -0.65, copper and zinc at -0.11, and lead at 0.21 millivolts for each kelvin.")
def ruler(c):
    page(c, FULL, 2.7)
    for y, words, z, marks in ((4.1, "mV/K", 0, (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5)), (2.4, "J/(K mol), one electron", 1, (-75, -50, -25, 0, 25)),
                               (0.8, "J/(K mol), two electrons", 2, (-150, -100, -50, 0, 50))):
        c.segment((X0, y), (X1, y), width=1.2)
        for m in marks:
            x = at(m if not z else 1000 * m / z / F)
            c.segment((x, y - 0.08), (x, y + 0.08), width=0.9)
            say(c, (x, y), f"{m:g}".replace("-", "−"), pos="below", gap=5)
        c.text((X0, y + 0.42), STRUT + words, pos="right", gap=0, color="mutedtext")
    c.segment((at(0), 0.8), (at(0), 4.1), width=0.5, dash="dotted", color="muted")
    for key, words, up in (("hydrogen", "hydrogen, oxygen: 2 electrons", 6.3), ("silver", "silver chloride: 1 electron", 5.55), ("copper", "copper, zinc: 2 electrons", 6.3), ("lead", "lead: 2 electrons", 5.55)):
        x = at(CELLS[key].slope)
        c.segment((x, 4.1), (x, up - 0.1), width=0.7, color="accent")
        c.circle((x, 4.1), 0.09, color="accent", fill="accent", layer=MARK)
        say(c, (x - 0.1, up + 0.13), words, pos="right", gap=0, color="accent")
