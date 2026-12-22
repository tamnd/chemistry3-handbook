"""P1, Chapter 7, fig:per-chromium-copper. Chromium and copper: what the rule gives, and what the atom does.
Energies of the lowest level of the other configuration above the ground state: NIST ASD, Cr I 3d4 4s2 (5D0) 0.961 eV and
Cu I 3d9 4s2 (2D5/2) 1.389 eV."""

from _p1_07 import ACC, boxes, fill, hund, measured

from chb.figlib import FULL, figure
from chb.figlib import elements as el

ABOVE = {"Cr": 0.96, "Cu": 1.39}


@figure("p1-07-chromium-copper", size=(FULL, 2.3), kind="drawing",
        alt="Chromium by the rule has four electrons in 3d and two in 4s. The measured ground state has five in 3d and one in 4s, all six "
            "unpaired. Copper by the rule has nine in 3d and two in 4s. The measured one has ten and one. The arrangement of the rule lies "
            "0.96 eV higher in chromium and 1.39 eV higher in copper.")
def chromium_copper(c):
    for col, s in enumerate(("Cr", "Cu")):
        x0, z = 6.5 * col, el.element(s).number
        c.label((x0 + 0.2, 2.9), rf"_{{{z}}}\mathrm{{{s}}} = [\mathrm{{Ar}}] + {z - 18}\,\mathrm{{electrons}}", pos="right", gap=0)
        for row, (held, word, colour) in enumerate(((measured(s), "measured: the lowest state", ACC),
                                                    (fill(z), f"by the rule: {ABOVE[s]:.2f} eV higher", "ink"))):
            y = 1.35 - 1.75 * row
            assert held["3d"] + held["4s"] == z - 18
            x = boxes(c, x0 + 0.2, y, hund("3d", held["3d"]), "3d", colour=colour)
            boxes(c, x + 0.3, y, hund("4s", held["4s"]), "4s", colour=colour)
            c.text((x0 + 0.2, y + 0.92), word, pos="right", gap=0, color=colour, size="small")
    assert measured("Cr")["3d"] == 5 and measured("Cu")["3d"] == 10
    c.view(-0.1, 12.5, -1.1, 3.3)
