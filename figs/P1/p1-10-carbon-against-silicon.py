"""P1, Chapter 10, fig:lew-carbon-against-silicon. Two double bonds or four single ones: the price for carbon and for silicon."""

from _p1_10 import MARK

from chb.figlib import FULL, figure

# CODATA key values (refs/cox1989) in kJ/mol; SiO2(g) from the WebBook (refs/linstrom2026); C-O from methanol as in Chapter 9
CO2 = 716.68 + 2 * 249.18 + 393.51
QUARTZ = 450.0 + 2 * 249.18 + 910.7
GAS = 450.0 + 2 * 249.18 + 305.43
NET = 4 * 327.4
assert [round(x) for x in (CO2, NET, GAS, QUARTZ)] == [1609, 1310, 1254, 1859]


@figure("p1-10-carbon-against-silicon", size=(FULL, 2.75), kind="graph",
        alt="Four bars, energies that come out when the solid or gas forms from single atoms, in kilojoules per mole of formula units. "
            "Carbon: with two double bonds 1609, with four single bonds 1310. Silicon: with two double bonds 1254, with four single "
            "bonds 1859. For carbon the double bonds win, for silicon the single ones.")
def carbon_silicon(c):
    c.fixed = 1.0
    k = 3.7 / 1000
    x0 = 4.6
    for (y, name, d, v, win) in ((4.6, "C", 2, CO2, True), (3.5, "C", 1, NET, False), (1.4, "Si", 2, GAS, False), (0.3, "Si", 1, QUARTZ, True)):
        c.polygon([(x0, y - 0.27), (x0 + k * v, y - 0.27), (x0 + k * v, y + 0.27), (x0, y + 0.27)], width=0.9, fill=MARK if win else "white")
        c.text((x0 + k * v, y), f"{v:.0f}", pos="right", gap=4)
        c.text((x0 - 0.2, y), "two double bonds" if d == 2 else "four single bonds", pos="left", gap=0)
    for y, w in ((4.05, "carbon"), (0.85, "silicon")):
        c.text((0.0, y), w, pos="right", gap=0, color=MARK)
    c.segment((x0, -0.15), (x0, 5.05), width=1.0)
