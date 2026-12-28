"""Q2, Chapter 1, fig:pln-apples. Two molecules in two sets of functions. A step along a line answers the question, a step across the lines does not."""
from _q2_01 import BAD, FULL, GOOD, HF, HYBRID, INK, KJ, box, figure, lines, page, rows

E = {(r["set"], r["structure"]): float(r["energy_Eh"]) for r in rows("Q2", "ethanol-and-ether", "extract", "energies.csv") if r["method"] == "HF"}
LINES = ("cc-pVDZ", "cc-pVTZ")


@figure("q2-01-apples-and-pears", size=(FULL, 2.7), kind="drawing",
        alt="Two rows of energies by Hartree-Fock. In cc-pVDZ and in cc-pVTZ an arrow leads along the row from ethanol to dimethyl ether, and each says 43 kilojoules per mole. "
            "A dashed arrow leads from ethanol in the first row to ether in the second row and says -90 kilojoules per mole. Beside it stand the words: another line, another zero.")
def apples(c):
    page(c, FULL, 2.7)
    x = (5.4, 11.2)
    for j, name in enumerate(("ethanol", "dimethyl ether")):
        lines(c, x[j], 6.3, name, color=(HF, HYBRID)[j])
    for i, s in enumerate(LINES):
        y = 4.95 - 3.6 * i
        lines(c, 0.3, y + 0.21, "Hartree-Fock", s, pos="right")
        for j, m in enumerate(("straight", "ether")):
            box(c, x[j] - 1.4, y - 0.5, x[j] + 1.4, y + 0.5, f"${E[s, m] - 1e-9:.5f}\\,E_\\mathrm{{h}}$", color=(HF, HYBRID)[j])
        gap = (E[s, "ether"] - E[s, "straight"]) * KJ
        c.arrow((x[0] + 1.5, y), (x[1] - 1.5, y), color=GOOD, width=1.6)
        lines(c, sum(x) / 2, y + 0.38, f"{gap:.0f} kJ/mol", color=GOOD)
    across = (E["cc-pVTZ", "ether"] - E["cc-pVDZ", "straight"]) * KJ
    assert round(across) == -90 and round((E["cc-pVDZ", "ether"] - E["cc-pVTZ", "straight"]) * KJ) == 176        # printed in the text
    c.arrow((x[0] + 0.8, 4.35), (x[1] - 0.8, 1.95), color=BAD, width=1.6, dash="dashed")
    lines(c, sum(x) / 2 + 1.3, 3.5, f"{across:.0f} kJ/mol".replace("-", "−"), color=BAD, pos="right")
    lines(c, 0.3, 3.15, "another line,", "another zero", pos="right", color=INK)
