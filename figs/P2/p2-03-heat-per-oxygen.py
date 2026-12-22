"""P2, Chapter 3, fig:hea-heat-per-oxygen. The heat of burning of ten fuels against the oxygen that they use, water as vapour."""

from _p2_03 import HEAT_OUT, SYSTEM, dh

from chb.figlib import WIDE, figure

RULE = 418.0             # kJ for each mole of O2, organic molecules: Schmidt-Rohr 2020
# name, record of the table, atoms C, H, O, then the side of the words and if the substance is an ordinary organic one
FUELS = [("hydrogen", "H2(g)", 0, 2, 0, "below right", False), ("carbon monoxide", "CO(g)", 1, 0, 1, "above", False),
         ("graphite", r"C(cr, \text{graphite})", 1, 0, 0, "below right", False), ("methanol", "CH3OH(l)", 1, 4, 1, "below right", True),
         ("methane", "CH4(g)", 1, 4, 0, "above left", True), ("acetic acid", "CH3COOH(l)", 2, 4, 2, "below right", True),
         ("ethyne", "C2H2(g)", 2, 2, 0, "above", False), ("ethene", "C2H4(g)", 2, 4, 0, "above", True),
         ("ethanol", "C2H5OH(l)", 2, 6, 1, "below right", True), ("ethane", "C2H6(g)", 2, 6, 0, "below right", True)]


def burn(species, c, h, o):
    """The oxygen in moles and the heat that comes out in kJ, for one mole of the fuel."""
    oxygen = c + h / 4 - o / 2
    return oxygen, -dh({species: 1, "O2(g)": oxygen}, {"CO2(g)": c, "H2O(g)": h / 2})


POINTS = {name: burn(s, c, h, o) for name, s, c, h, o, _, _ in FUELS}
assert {n: round(q / x) for n, (x, q) in POINTS.items()} == {
    "hydrogen": 484, "carbon monoxide": 566, "graphite": 394, "methanol": 426, "methane": 401, "acetic acid": 393, "ethyne": 502,
    "ethene": 441, "ethanol": 412, "ethane": 408}
assert round(POINTS["methanol"][1]) == 638 and round(POINTS["ethane"][1]) == 1428


@figure("p2-03-heat-per-oxygen", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="A graph of the heat of burning for one mole of fuel against the moles of oxygen that it uses. Methanol, methane, "
            "acetic acid, ethene, ethanol, ethane and graphite lie near a line through zero with the slope 418 kilojoules for "
            "each mole of oxygen. Hydrogen, carbon monoxide and ethyne lie above it.")
def heat_per_oxygen(c):
    c.view(-0.62, 4.25, -330, 1900)
    c.segment((0, 0), (4.1, 0), width=0.8)
    c.segment((0, 0), (0, 1700), width=0.8)
    for x in range(1, 5):
        c.segment((x, 0), (x, -28), width=0.6)
        c.label((x, -28), str(x), pos="below", size="footnotesize", tick=True)
    for y in range(0, 1501, 500):
        c.segment((0, y), (-0.05, y), width=0.6)
        c.label((-0.05, y), str(y), pos="left", size="footnotesize", tick=True)
    c.segment((0, 0), (4.0, 4.0 * RULE), color="muted", width=1.0)
    c.text((3.72, 3.72 * RULE), "418 kJ for each mol of oxygen", pos="above left", color="muted", size="footnotesize")
    for name, _, _, _, _, side, organic in FUELS:
        x, q = POINTS[name]
        c.point((x, q), color=SYSTEM if organic else HEAT_OUT, hollow=not organic, r=2.2)
        if name == "carbon monoxide":                       # no room beside its point
            c.segment((0.36, 480), (x - 0.03, q + 40), width=0.5, color="muted")
            c.text((0.08, 540), name, pos="right", gap=0, size="footnotesize")
        else:
            c.text((x, q), name, pos=side, gap=3, size="footnotesize")
    c.text((2.05, -250), "oxygen used (mol for each mol of fuel)", pos="center")
    c.text((-0.1, 1820), "heat that comes out (kJ/mol)", pos="right")
