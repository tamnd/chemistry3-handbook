"""M3, Chapter 5, fig:idx-strength-map. Strength against density with a guide line of the slope 1.5 through steel. Data: map-of-solids."""

from _propmap import FULL, METAL, SOLID, figure, guide, note, page, paper, say, solids

SIDES = {"St": "above", "Al": "left", "Ti": "right", "Mg": "below", "CF": "above", "Oa": "above", "Pi": "above", "Ba": "above", "Ao": "right", "Gl": "below", "Co": "right", "PE": "below", "PC": "below", "Ny": "above"}


@figure("m3-05-strength-on-a-map", size=(FULL, 3.4), kind="graph",
        alt="Strength against density with powers of ten on both sides. Carbon fibre in resin and the titanium alloy stand highest. Steel and the aluminium alloy stand at one height, steel far to the right. Woods are at the left. A line of the slope 1.5 through steel leaves copper and "
            "concrete below it. Window glass lies on it, and all others above it.")
def strength(c):
    page(c, FULL, 3.4)
    at = paper(c, (1.6, 1.3, 12.6, 7.6), (0.1, 20), (1, 2000), "density in g/cm³", "strength in MPa")
    guide(c, at, 1.5, (7.86, 248), METAL, 1.6)
    solids(c, at, [k for k, s in SOLID.items() if s["strength"]], SIDES, what="strength")
    say(c, at(0.55, 3.0)[0], at(0.55, 3.0)[1], "slope 1.5", pos="right", color=METAL)
    note(c, 13.3, 0.3, "measured")
