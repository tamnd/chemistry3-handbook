"""M3, Chapter 5, fig:idx-guide. The guide line with the slope 2, moved up from steel to pine. Data: map-of-solids."""

from _propmap import (
    FULL,
    METAL,
    SOLID,
    WOOD,
    arrow,
    figure,
    guide,
    note,
    page,
    paper,
    say,
    solids,
)

SIDES = {"Mg": "left", "Ti": "right", "Ny": "right", "PC": "below", "St": "below", "Al": "right", "Gl": "above", "CF": "above", "Pi": "below", "Ba": "above", "GF": "below", "PE": "left"}


@figure("m3-05-pole-on-a-map", size=(FULL, 3.5), kind="graph",
        alt="The upper right part of the map, with three parallel lines of the slope 2. The lowest goes through steel, the next through the aluminium alloy, the highest through pine. Carbon fibre in resin, balsa and diamond still lie "
            "above the highest line. An arrow shows the way that the line is moved, up and to the left.")
def moved(c):
    page(c, FULL, 3.5)
    at = paper(c, (1.6, 1.3, 12.6, 7.9), (0.1, 20), (0.8, 2000), "density in g/cm³", "modulus in GPa")
    keys = [k for k, s in SOLID.items() if s["family"] != "foam" and k not in ("Ru", "PS", "Co")]
    guide(c, at, 2, (7.86, 200), METAL, 1.4)
    guide(c, at, 2, (2.71, 68.3), METAL, 1.4)
    guide(c, at, 2, (0.46, 9.2), WOOD, 2.2)
    solids(c, at, keys, SIDES)
    say(c, 13.0, at(20, 1295)[1], "1.80", color=METAL)
    say(c, at(14.66, 2000)[0], 8.2, "3.05", color=METAL)
    say(c, at(6.78, 2000)[0], 8.2, "6.59", color=WOOD)
    arrow(c, at(5.2, 5), at(1.35, 9.5), "#BE123C", 2.0)
    say(c, at(5.6, 4.2)[0], at(5.6, 4.2)[1], "better poles", pos="right", color="#BE123C")
    note(c, 13.3, 0.3, "dots measured, lines computed")
