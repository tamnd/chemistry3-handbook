"""M3, Chapter 5, fig:idx-foam. Polystyrene and its foams on the map, with the line of the model E = E0 (rho/rho0)^2. Data: map-of-solids."""

from _propmap import (
    FOAM,
    FULL,
    METAL,
    POLYMER,
    SOLID,
    figure,
    note,
    page,
    paper,
    say,
    solids,
)


@figure("m3-05-foam-goes-down-and-left", size=(FULL, 3.3), kind="graph",
        alt="The map for light solids. From solid polystyrene a line of the slope 2 runs down to the left. The denser foam lies a little below it and the lighter foam a little above it. A second line runs down from the aluminium alloy, and the foam of aluminium lies clearly below it.")
def foam(c):
    page(c, FULL, 3.3)
    at = paper(c, (1.7, 1.3, 12.6, 7.4), (0.01, 5), (0.001, 200), "density in g/cm³", "modulus in GPa")
    ps, al = SOLID["PS"], SOLID["Al"]
    c.path([at(ps["rho"], ps["E"]), at(0.0185, ps["E"] * (0.0185 / ps["rho"]) ** 2)], color=POLYMER, width=1.8)
    c.path([at(al["rho"], al["E"]), at(0.03, al["E"] * (0.03 / al["rho"]) ** 2)], color=METAL, width=1.8)
    solids(c, at, ("PS", "F1", "F2", "F3", "Al"), {"PS": "right", "F1": "above", "F2": "below", "F3": "below", "Al": "above"})
    say(c, at(0.115, 0.018)[0], at(0.115, 0.018)[1], "model, slope 2", pos="right", color=POLYMER)
    say(c, at(0.11, 0.45)[0], at(0.11, 0.45)[1], "model, slope 2", pos="left", color=METAL)
    say(c, at(0.6, 0.004)[0], at(0.6, 0.004)[1], "more and more pores: down", "and to the left", color=FOAM)
    note(c, 13.3, 0.3, "dots measured, lines model")
