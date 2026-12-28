"""Q2, Chapter 2, fig:lev-map. The errors of one water molecule on the map of method and set. Data: data/Q2/many-levels, water-map.csv."""
from _q2_02 import BACK, BAD, COLOUR, FULL, INK, STRUT, figure, lines, num, page, tint, water_map

SETS = {"STO-3G": 7, "6-31G*": 19, "cc-pVDZ": 24, "aug-cc-pVDZ": 41, "cc-pVTZ": 58, "aug-cc-pVTZ": 92, "aug-cc-pVQZ": 172}      # functions of water
METHODS = ("HF", "LDA", "PBE", "B3LYP", "PBE0", "MP2", "CCSD(T)")
SIDE, HIGH = 0.79, 0.66


def shade(error, full):
    return tint(BAD, 0.97 - 0.62 * min(1, (abs(error) / full) ** 0.6))


@figure("q2-02-map-of-method-and-set", size=(FULL, 3.0), kind="drawing",
        alt="Two maps with seven columns for sets with 7 to 172 functions and seven rows for methods from HF to CCSD(T). Left stand the errors of the energy of making water from its gases, right the errors of the dipole moment. "
            "Large errors have a dark field. The fields become lighter to the right, but not evenly. The row of CCSD(T) has no dipole moments.")
def water(c):
    page(c, FULL, 3.0)
    data = water_map()
    for part, (x0, title, full) in enumerate(((1.55, "energy of making water, kJ/mol", 250), (7.8, "dipole moment, 0.01 D", 35))):
        c.text((x0 + 3.5 * SIDE, 7.3), STRUT + title)
        for i, (basis, size) in enumerate(SETS.items()):
            c.text((x0 + (i + 0.5) * SIDE, 1.72), STRUT + str(size), size="small")
            for j, method in enumerate(METHODS):
                x, y, v = x0 + i * SIDE, 2.0 + j * HIGH, data[method, basis][part]
                error = None if v is None else v if part == 0 else 100 * (v - 1.855)
                c.polygon([(x, y), (x + SIDE, y), (x + SIDE, y + HIGH), (x, y + HIGH)], color="light", width=0.8, fill="white" if error is None else shade(error, full), layer=BACK)
                word = "" if error is None else num(error, 0, sign=True) if round(error) else "0"
                c.text((x + SIDE / 2, y + HIGH / 2), STRUT + word, size="small", color="muted" if error is None else INK)
    for j, method in enumerate(METHODS):
        c.text((1.45, 2.0 + (j + 0.5) * HIGH), STRUT + method, pos="left", gap=0, color=COLOUR[method])
    lines(c, 0.0, 1.72, "functions", pos="right", size="small")
    lines(c, 0.0, 1.1, "7 STO-3G, 19 6-31G*, 24 cc-pVDZ, 41 aug-cc-pVDZ, 58 cc-pVTZ,", "92 aug-cc-pVTZ, 172 aug-cc-pVQZ. A dark field has a large error.", pos="right", size="small", color="muted")
