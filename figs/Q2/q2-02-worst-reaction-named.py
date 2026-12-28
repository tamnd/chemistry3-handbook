"""Q2, Chapter 2, fig:lev-worst. The largest error of each method with its reaction. Data: data/Q2/many-levels, errors.csv."""
from _q2_02 import COLOUR, FULL, STRUT, bar, figure, level, num, page
from _q2_02_shop import formula, shop

REACTIONS = {
    "ammonia": "N2 + 3 H2 -> 2 NH3", "shift": "CO + H2O -> CO2 + H2", "methane": "CO + 3 H2 -> CH4 + H2O", "methanol": "CO + 2 H2 -> CH3OH",
    "ethane": "C2H4 + H2 -> C2H6", "ethene": "C2H2 + H2 -> C2H4", "ethanol": "C2H4 + H2O -> C2H5OH", "ring-open": "C2H4O -> CH3CHO",
    "burning": "CH4 + 2 O2 -> CO2 + 2 H2O", "formaldehyde": "CH2O + H2 -> CH3OH", "split": "C2H6 + H2 -> 2 CH4", "ring-to-ethanol": "C2H4O + H2 -> C2H5OH",
    "ethanal": "CH3CHO + H2 -> C2H5OH", "allene": "CH2CCH2 -> CH3CCH", "water": "2 H2 + O2 -> 2 H2O",
}


@figure("q2-02-worst-reaction-named", size=(FULL, 2.5), kind="drawing",
        alt="Nine lines, one for each method. Each has the name, a bar for the largest error of the method in kJ/mol, to the left when it is negative, and the equation of the reaction where it happened. "
            "The bar of the first line is much longer than the others.")
def worst(c):
    page(c, FULL, 2.5)
    data = shop()
    values = [b["worst"][1] for b in data.values()]
    low, high = min(0, *values), max(0, *values)
    left, right = 4.35, 8.05
    unit = (right - left) / (high - low)
    zero = left - low * unit
    for i, ((m, basis), b) in enumerate(data.items()):
        name, v = b["worst"]
        y = 5.25 - 0.56 * i
        c.text((0.05, y), STRUT + level(m, basis), pos="right", gap=0, color=COLOUR[m])
        bar(c, min(zero, zero + v * unit), y - 0.17, max(zero, zero + v * unit), y + 0.17, COLOUR[m])
        inside = v < 0 and zero - left < 0.95
        c.text((zero + (v * unit if v > 0 else 0), y) if v > 0 or inside else (zero + v * unit, y), STRUT + num(v, 0, sign=True), pos="right" if v > 0 or inside else "left", gap=3, size="small")
        c.text((9.1, y), STRUT + formula(REACTIONS[name]), pos="right", gap=0, size="small")
    c.segment((zero, 0.4), (zero, 5.6), color="muted", width=0.9)
    c.text((zero, 5.95), STRUT + "largest error, kJ/mol")
    c.text((9.1, 5.95), STRUT + "where it happened", pos="right", gap=0)
