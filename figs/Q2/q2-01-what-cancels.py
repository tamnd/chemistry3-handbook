"""Q2, Chapter 1, fig:pln-what-cancels. Two total energies that fall a long way, and their difference that hardly moves."""
from _q2_01 import FORCE, FULL, HF, HYBRID, KJ, MEASURED, computed, figure, frame, lines, math, page, rows

NAMES = {"sto-3g": "STO-3G", "3-21g": "3-21G", "6-31g*": "6-31G*", "def2-svp": "def2-SVP", "cc-pvdz": "cc-pVDZ", "def2-tzvp": "def2-TZVP", "cc-pvtz": "cc-pVTZ",
         "def2-qzvp": "def2-QZVP"}
E = {(r["set"], r["structure"]): float(r["energy_Eh"]) for r in rows("Q2", "ethanol-and-ether", "extract", "energies.csv") if r["method"] == "HF"}


@figure("q2-01-what-cancels", size=(FULL, 3.4), kind="graph",
        alt="TODO")
def cancels(c):
    page(c, FULL, 3.4)
    low = min(E.values())
    up = {k: (v - low) * KJ for k, v in E.items()}
    sets = sorted(NAMES, key=lambda s: -up[s, "straight"])
    gaps = [up[s, "ether"] - up[s, "straight"] for s in sets]
    print(sets, [round(up[s, "straight"]) for s in sets], [round(g, 1) for g in gaps])
    top = 2000 * math.ceil(max(up.values()) / 2000)
    left = frame(c, (0, top), (0.4, 8.6), (2.2, 1.35, 7.3, 7.3))
    left.axes("", "", xticks=range(0, top + 1, 2000), yticks=(), grid=True, over=0)
    right = frame(c, (0, 80), (0.4, 8.6), (8.1, 1.35, 13.0, 7.3))
    right.axes("", "", xticks=range(0, 81, 20), yticks=(), grid=True, over=0)
    right.path([(49.9, 0.4), (49.9, 8.6)], color=MEASURED, dash="dashed", width=1.0)
    for i, s in enumerate(sets):
        y = 8 - i
        c.text(left(0, y) - (0.15, 0), NAMES[s], pos="left", gap=0)
        computed(c, left(up[s, "ether"], y + 0.13), HYBRID)
        computed(c, left(up[s, "straight"], y - 0.13), HF)
        computed(c, right(gaps[i], y), FORCE)
        c.text(right(gaps[i], y) + (0.15, 0), f"{gaps[i]:.1f}", pos="right", color=FORCE, gap=0)
    lines(c, 0.2, 8.1, "total energy above the lowest one", pos="right")
    lines(c, 8.1, 8.1, "ether minus ethanol", pos="right")
    lines(c, 4.75, 0.35, "kJ/mol")
    lines(c, 10.55, 0.35, "kJ/mol")
