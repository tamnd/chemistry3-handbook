"""M3, Chapter 5, fig:idx-empty. The map without its dots: where families lie, and why two corners stay empty. Data: map-of-solids."""

from _propmap import (
    CERAMIC,
    COMPOSITE,
    FOAM,
    FULL,
    METAL,
    POLYMER,
    SOLID,
    WOOD,
    arrow,
    field,
    figure,
    note,
    page,
    paper,
    say,
    tint,
)

EMPTY = "#BE123C"


@figure("m3-05-empty-corners", size=(FULL, 3.5), kind="graph",
        alt="The map with pale fields and no dots. The upper left corner is marked as empty: there a solid would need few atoms and strong bonds in all directions. The lower right corner is empty, too: there a solid would need heavy atoms that hold each other weakly. "
            "An arrow along the bottom says heavier atoms, closer together. An arrow along the side says stronger springs between atoms.")
def corners(c):
    page(c, FULL, 3.5)
    at = paper(c, (1.6, 1.3, 12.6, 7.9), (0.01, 20), (0.001, 2000), "", "modulus in GPa", fine=False)
    for family, ink in (("metal", METAL), ("ceramic", CERAMIC), ("wood", WOOD), ("composite", COMPOSITE), ("foam", FOAM)):
        field(c, at, [k for k, s in SOLID.items() if s["family"] == family], ink, 0.28, striped=family == "composite")
    field(c, at, ("PE", "PC", "Ny", "PS"), POLYMER, 0.28)
    field(c, at, ("Ru",), POLYMER, 0.28)
    c.rounded_rect(2.1, 5.9, 6.4, 7.7, 0.3, color=EMPTY, width=1.3, dash="dashed", fill=tint(EMPTY, 0.95))
    say(c, 4.25, 7.22, "empty: few atoms", "with strong bonds", "on every side", color=EMPTY)
    c.rounded_rect(9.35, 1.5, 12.5, 3.75, 0.3, color=EMPTY, width=1.3, dash="dashed", fill=tint(EMPTY, 0.95))
    say(c, 10.92, 3.25, "empty: heavy", "atoms that hold", "each other", "weakly", color=EMPTY)
    arrow(c, (3.0, 0.55), (10.6, 0.55), "ink", 1.2)
    say(c, 6.8, 0.22, "density: heavier atoms, packed more closely", color="ink")
    say(c, 6.0, 8.45, "up: stronger springs between the atoms", pos="right", color="ink")
    note(c, 13.35, 0.7, "measured")
