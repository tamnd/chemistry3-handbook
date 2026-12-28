"""M3, Chapter 5, fig:idx-three-lines. Lines with the slopes 1, 2 and 3 through steel, and the solids that lie above each. Data: map-of-solids."""

from _propmap import (
    CERAMIC,
    FULL,
    LOAD,
    METAL,
    SOLID,
    figure,
    guide,
    note,
    page,
    paper,
    say,
    solids,
)

SIDES = {"Gl": "above", "CF": "above", "Pi": "below", "Oa": "below", "Ba": "right", "GF": "below", "PE": "left", "Mg": "above", "Ti": "above", "Al": "below", "St": "above", "Ny": "right", "PC": "below"}


@figure("m3-05-three-slopes-on-a-map", size=(FULL, 3.5), kind="graph",
        alt="The same part of the map with three lines through the dot of steel. The line of slope 1 runs flat, and the alloys of aluminium, titanium and magnesium lie on it. Below the line of slope 2 lie copper, polyethylene, polycarbonate and nylon. The line of slope 3 is the steepest, "
            "and all solids except copper lie on its left side.")
def three(c):
    page(c, FULL, 3.5)
    at = paper(c, (1.6, 1.3, 12.6, 7.9), (0.1, 20), (0.8, 2000), "density in g/cm³", "modulus in GPa")
    keys = [k for k, s in SOLID.items() if s["family"] != "foam" and k not in ("Ru", "PS", "Co")]
    for slope, ink in ((1, LOAD), (2, METAL), (3, CERAMIC)):
        guide(c, at, slope, (7.86, 200), ink, 1.8)
    solids(c, at, keys, SIDES)
    say(c, at(0.115, 40)[0], at(0.115, 40)[1], "slope 1, a rod in a pull", pos="right", color=LOAD)
    say(c, at(0.115, 1.5)[0], at(0.115, 1.5)[1], "slope 2, a pole", pos="right", color=METAL)
    say(c, at(2.1, 1.5)[0], at(2.1, 1.5)[1], "slope 3, a plate", pos="right", color=CERAMIC)
    note(c, 13.3, 0.3, "dots measured, lines computed")
