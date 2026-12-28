"""Q2, Chapter 12, fig:err-three-ways. The error of the energy of ethanol by three ways. Data: data/Q2/many-levels and data/Q2/free-atoms."""
from _q2_12 import FULL, HF, HYBRID, INK, SLOPE, WAVE, bar, figure, lines, num, page, rows

KJ = 2625.4996
E = {(r["method"], r["set"], r["molecule"]): KJ * float(r["energy_Eh"]) for r in rows("Q2", "many-levels", "extract", "energies.csv")}
E.update({(r["method"], r["set"], r["atom"]): KJ * float(r["energy_Eh"]) for r in rows("Q2", "free-atoms", "extract", "energies.csv")})
REF = {r["molecule"]: -4.184 * float(r["to_atoms_kcal_mol"]) for r in rows("Q2", "many-levels", "extract", "reference.csv")}
WAYS = (("from the atoms", {"C": 2, "H": 6, "O": 1, "ethanol": -1}, 3394.2),
        ("from two gases", {"ethanol": 1, "h2o": 1, "co": -2, "h2": -4}, -363.1),
        ("with equal bonds", {"ethanol": 1, "ch4": 1, "methanol": -1, "c2h6": -1}, -21.3))
SHOWN = (("HF", "HF", HF), ("PBE", "PBE", SLOPE), ("B3LYP", "B3LYP", HYBRID), ("wB97X-D", r"$\omega$B97X-D", HYBRID), ("MP2", "MP2", WAVE), ("CCSD(T)", "CCSD(T)", WAVE))
# The table of sec:err-three-ways, in kJ/mol
TABLE = {("HF", "STO-3G"): (-421.5, -103.3, 10.3), ("HF", "cc-pVTZ"): (-900.3, 85.2, 3.2), ("PBE", "cc-pVTZ"): (41.4, -35.8, 0.6),
         ("B3LYP", "6-31G*"): (-36.3, 43.0, 1.9), ("B3LYP", "cc-pVTZ"): (-23.0, 18.3, 1.2), ("wB97X-D", "cc-pVTZ"): (-17.7, -23.9, 1.3),
         ("MP2", "cc-pVTZ"): (-50.5, 13.8, -1.3), ("CCSD(T)", "cc-pVDZ"): (-251.1, 100.0, 2.3), ("CCSD(T)", "cc-pVTZ"): (-84.0, 30.0, 0.2)}
MISS = {}
for name, n, want in WAYS:
    known = sum(k * REF.get(m, 0) for m, k in n.items())
    assert abs(known - want) < 0.06, name
    for m, b in TABLE:
        MISS.setdefault((m, b), []).append(sum(k * E[m, b, x] for x, k in n.items()) - known)
for k, v in TABLE.items():
    assert all(abs(x - y) < 0.06 for x, y in zip(MISS[k], v, strict=True)), (k, MISS[k])


@figure("q2-12-three-ways-to-one-heat", size=(FULL, 3.1), kind="graph",
        alt="Three groups of bars, one for each way, with the errors of six methods in kJ/mol. From the atoms: HF minus 900, PBE plus 41, B3LYP minus 23, omega-B97X-D minus 18, MP2 minus 51, CCSD(T) minus 84. "
            "From two gases: plus 85, minus 36, plus 18, minus 24, plus 14 and plus 30. With equal bonds all errors lie between minus 1.3 and plus 3.2, and no bar can be seen.")
def chart(c):
    page(c, FULL, 3.1)
    for j, ((name, _, _), x0, scale) in enumerate(zip(WAYS, (6.3, 8.9, 11.9), (3.3, 3.3, 3.3), strict=True)):
        lines(c, x0 - (0.9 if j == 0 else 0), 7.35, name, size="footnotesize")
        c.segment((x0, 0.75), (x0, 6.9), color="muted", width=0.8)
        for i, (m, _, col) in enumerate(SHOWN):
            v = MISS[m, "cc-pVTZ"][j]
            y = 6.35 - 1.0 * i
            w = scale * v / 900.3
            if abs(w) > 0.01:
                bar(c, min(x0, x0 + w), y - 0.24, max(x0, x0 + w), y + 0.24, col, k=0.5)
            word = num(v, 0 if abs(v) > 10 else 1, sign=True)
            lines(c, x0 + (0.12 if v < 0 else -0.12), y, word, pos="right" if v < 0 else "left", color=col, size="footnotesize")
    for i, (_, name, col) in enumerate(SHOWN):
        lines(c, 0.2, 6.35 - 1.0 * i, name, pos="right", color=col, size="footnotesize")
    lines(c, 0.2, 0.3, "computed minus reference, kJ/mol, all in cc-pVTZ", pos="right", color=INK, size="footnotesize")
