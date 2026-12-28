"""Q2, Chapter 12, fig:err-per-molecule. The error of the energy that takes a molecule apart, against the number of its atoms. Data: data/Q2/many-levels and data/Q2/free-atoms."""
from _q2_12 import FULL, HYBRID, WAVE, computed, count, figure, frame, lines, num, page, rows

KJ = 2625.4996
FORMULA = {"n2": "N2", "h2": "H2", "nh3": "NH3", "co": "CO", "h2o": "H2O", "co2": "CO2", "ch4": "CH4", "methanol": "CH4O", "c2h4": "C2H4", "c2h6": "C2H6", "c2h2": "C2H2",
           "ethanol": "C2H6O", "oxirane": "C2H4O", "acetaldehyde": "C2H4O", "o2": "O2", "h2co": "CH2O", "allene": "C3H4", "propyne": "C3H4"}
E = {(r["method"], r["set"], r["molecule"]): KJ * float(r["energy_Eh"]) for r in rows("Q2", "many-levels", "extract", "energies.csv")}
A = {(r["method"], r["set"], r["atom"]): KJ * float(r["energy_Eh"]) for r in rows("Q2", "free-atoms", "extract", "energies.csv")}
REF = {r["molecule"]: 4.184 * float(r["to_atoms_kcal_mol"]) for r in rows("Q2", "many-levels", "extract", "reference.csv")}
assert set(FORMULA) == set(REF) and len(REF) == 18
SIZE = {n: count(f, *"CHNO") for n, f in FORMULA.items()}
PAIRS = (("h2", "ch4"), ("ch4", "c2h6"), ("h2o", "methanol"), ("methanol", "ethanol"), ("h2co", "acetaldehyde"), ("c2h2", "propyne"))      # one CH2 more
LEVELS = sorted({k[:2] for k in E})
MISS = {(*k, n): sum(count(f, a) * A[*k, a] for a in "CHNO") - E[*k, n] - REF[n] for k in LEVELS for n, f in FORMULA.items()}
STEP = {k: [round(MISS[*k, y] - MISS[*k, x], 1) for x, y in PAIRS] for k in LEVELS}
SHOWN = (("CCSD(T)", "cc-pVTZ", WAVE), ("B3LYP", "cc-pVTZ", HYBRID))


def size(k, names=REF):
    return sum(abs(MISS[*k, n]) for n in names) / len(names)


# The numbers of sec:err-that-grow and of ex:err-fifteen
HF, CC, BL = ("HF", "cc-pVTZ"), ("CCSD(T)", "cc-pVTZ"), ("B3LYP", "cc-pVTZ")
assert STEP[CC] == [-26.5, -27.4, -23.3, -27.5, -29.2, -28.3] and STEP[BL] == [-0.4, -8.3, 6.5, -9.5, -5.1, -2.7]
assert min(STEP[HF]) == -294.6 and max(STEP[HF]) == -277.8
assert [round(size(k), 1) for k in (HF, CC, BL)] == [546.1, 52.8, 10.0]
R = {}
for r in rows("Q2", "many-levels", "extract", "errors.csv"):
    kind = "oxygen" if r["reaction"] in ("burning", "water") else "carbon monoxide" if r["reaction"] in ("shift", "methane", "methanol") else "other"
    R.setdefault((r["method"], r["set"], kind), []).append(abs(float(r["error_kJ_mol"])))
MEAN = {k: round(sum(v) / len(v), 1) for k, v in R.items()}
for k, want in ((HF, [115.0, 29.9, 9.7]), (CC, [31.5, 10.3, 4.1])):
    assert [MEAN[*k, w] for w in ("oxygen", "carbon monoxide", "other")] == want


@figure("q2-12-error-per-molecule-or-atom", size=(FULL, 3.0), kind="graph",
        alt="Error in kJ/mol against the number of atoms, for 18 molecules and two methods. The points of B3LYP lie between minus 23 and plus 12 without a clear order. "
            "The points of CCSD(T) fall from minus 5 for two atoms to minus 84 for nine, and the dashed lines that join molecules with one more CH2 group all have about the same height, 23 to 29.")
def chart(c):
    page(c, FULL, 3.0)
    f = frame(c, (1.5, 9.5), (-90, 20), (1.6, 1.25, 10.9, 6.7))
    t = tuple(range(-80, 21, 20))
    f.axes("", "", xticks=tuple(range(2, 10)), yticks=t, yticklabels=[num(v, 0) for v in t], over=0)
    c.segment(f(1.5, 0), f(9.5, 0), color="muted", width=1.0)
    for m, b, col in SHOWN:
        if m == "CCSD(T)":
            for x, y in PAIRS:
                c.segment(f(SIZE[x], MISS[m, b, x]), f(SIZE[y], MISS[m, b, y]), color=col, width=0.8, dash="dashed")
        for n in REF:
            assert -90 < MISS[m, b, n] < 20
            computed(c, f(SIZE[n], MISS[m, b, n]), col)
        lines(c, f(9.2, 0)[0] + 0.2, f(0, MISS[m, b, "ethanol"])[1], m, pos="right", color=col, size="footnotesize")
    lines(c, 6.2, 0.35, "atoms in the molecule", size="footnotesize")
    lines(c, 0.2, 7.25, "computed minus reference, kJ/mol", pos="right", size="footnotesize")
