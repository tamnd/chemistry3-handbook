"""M3, Chapter 5, fig:idx-map. Modulus against density for 21 solids on paper with powers of ten. Data: map-of-solids."""

from _propmap import (
    CERAMIC,
    COMPOSITE,
    FOAM,
    FULL,
    METAL,
    POLYMER,
    SOLID,
    WOOD,
    field,
    figure,
    note,
    page,
    paper,
    say,
    solids,
)


@figure("m3-05-a-map-of-stiffness", size=(FULL, 3.6), kind="graph",
        alt="A map with powers of ten on both sides, density from 0.01 to 20 grams per cubic centimetre, modulus from 0.001 to 2000 gigapascals. Pale fields: foams at the lower left, rubber alone at "
            "the bottom, polymers in the middle, woods above them and to the left, composites, ceramics with diamond at the top, metals at the upper right. The upper left and the lower right are empty.")
def the_map(c):
    page(c, FULL, 3.6)
    at = paper(c, (1.6, 1.3, 12.7, 8.3), (0.01, 20), (0.001, 2000), "density in g/cm³", "modulus in GPa")
    fields = (("metal", METAL, "metals", (12.0, 5.95)), ("ceramic", CERAMIC, "ceramics", (8.75, 8.05)), ("wood", WOOD, "woods", (5.6, 6.1)),
              ("composite", COMPOSITE, "composites", (7.3, 6.95)), ("foam", FOAM, "foams", (5.35, 2.35)))  # fmt: skip
    for family, ink, name, where in fields:
        field(c, at, [k for k, s in SOLID.items() if s["family"] == family], ink, 0.3, name, where, striped=family == "composite")
    field(c, at, ("PE", "PC", "Ny", "PS"), POLYMER, 0.3, "polymers", (10.4, 5.1))
    field(c, at, ("Ru",), POLYMER, 0.3, "rubber", (9.6, 2.75))
    sides = {"St": "above", "Cu": "below", "Ti": "below", "Al": "right", "Mg": "left", "Co": "below", "Gl": "above", "GF": "below", "PE": "below", "PC": "right", "Ny": "above", "PS": "left",
             "Oa": "above", "Pi": "above", "Ba": "above", "CF": "above", "F1": "above", "F2": "above", "F3": "above"}  # fmt: skip
    solids(c, at, list(SOLID), sides)
    say(c, 3.6, 7.2, "light and stiff:", "empty", color="mutedtext")
    say(c, 11.6, 3.0, "heavy and", "yielding: empty", color="mutedtext")
    note(c, 13.3, 0.25, "measured")
