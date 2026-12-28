"""Q2, Chapter 2, fig:lev-map. The errors of one water molecule on the map of method and set. Data: data/Q2/water-map, map.csv."""
from _q2_02 import BACK, COLOUR, FULL, INK, STRUT, WAVE, figure, lines, math, num, page, table, tint

SETS = ("sto-3g", "6-31g", "6-31g*", "cc-pvdz", "aug-cc-pvdz", "cc-pvtz", "aug-cc-pvtz", "cc-pvqz")
METHODS = ("HF", "LDA", "PBE", "B3LYP", "PBE0", "MP2", "CCSD(T)")
SIDE, HIGH = 0.73, 0.66


def shade(seconds, low, high):
    k = (math.log10(seconds) - math.log10(low)) / (math.log10(high) - math.log10(low))
    return tint(WAVE, 0.95 - 0.6 * min(1, max(0, k)))


@figure("q2-02-map-of-method-and-set", size=(FULL, 3.0), kind="drawing",
        alt="Two maps with eight columns for sets with 7 to 115 functions and seven rows for methods from HF to CCSD(T). Left stand the errors of the energy that takes water apart, right the errors of the dipole moment. "
            "The fields become darker to the right and upwards, because the energy takes longer.")
def water(c):
    page(c, FULL, 3.0)
    data = {(r["method"], r["set"]): r for r in table("water-map", "map")}
    times = [float(r["processor_s"]) for r in data.values()]
    low, high = min(times), max(times)
    for x0, title, key, minus, scale in ((1.45, "energy to atoms, kJ/mol", "to_atoms_kJ_mol", 974.8, 1), (7.55, "dipole moment, 0.01 D", "dipole_D", 1.855, 100)):
        c.text((x0 + 4 * SIDE, 7.3), STRUT + title)
        for i, basis in enumerate(SETS):
            r = data["HF", basis]
            c.text((x0 + (i + 0.5) * SIDE, 1.72), STRUT + r["functions"], size="small")
            for j, method in enumerate(METHODS):
                r, y = data[method, basis], 2.0 + j * HIGH
                x = x0 + i * SIDE
                c.polygon([(x, y), (x + SIDE, y), (x + SIDE, y + HIGH), (x, y + HIGH)], color="white", width=0.8, fill=shade(float(r["processor_s"]), low, high), layer=BACK)
                error = scale * (float(r[key]) - minus)
                c.text((x + SIDE / 2, y + HIGH / 2), STRUT + (num(error, 0, sign=True) if round(error) else "0"), size="small", color=INK)
    for j, method in enumerate(METHODS):
        c.text((1.35, 2.0 + (j + 0.5) * HIGH), STRUT + method, pos="left", gap=0, color=COLOUR[method])
    lines(c, 0.1, 1.72, "functions", pos="right", size="small")
    lines(c, 0.1, 1.1, "7 STO-3G, 13 6-31G, 18 6-31G*, 24 cc-pVDZ, 41 aug-cc-pVDZ,", "58 cc-pVTZ, 92 aug-cc-pVTZ, 115 cc-pVQZ", pos="right", size="small", color="muted")
    c.text((11.3, 1.12), STRUT + "processor time", size="small", color="muted")
    for k in range(5):
        t = low * (high / low) ** (k / 4)
        c.polygon([(9.2 + 0.84 * k, 0.5), (10.04 + 0.84 * k, 0.5), (10.04 + 0.84 * k, 0.8), (9.2 + 0.84 * k, 0.8)], color="white", width=0.6, fill=shade(t, low, high), layer=BACK)
    c.text((9.2, 0.25), STRUT + f"{low:.1f} s", size="small", pos="right", gap=0)
    c.text((13.4, 0.25), STRUT + f"{high:.0f} s", size="small", pos="left", gap=0)
