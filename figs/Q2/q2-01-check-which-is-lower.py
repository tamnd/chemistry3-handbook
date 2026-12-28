"""Q2, Chapter 1, fig:pln-which-is-lower. Two molecules, each with its total energy. Which one is more stable?"""
from _q2_01 import ETHANOL, FULL, HYBRID, WATER, card, ethanol, figure, lines, middle, page, rows, structure

E = {(r["set"], r["structure"]): float(r["energy_Eh"]) for r in rows("Q2", "ethanol-and-ether", "extract", "energies.csv") if r["method"] == "HF"}


@figure("q2-01-check-which-is-lower", size=(FULL, 2.0), kind="drawing",
        alt="Two cards. Left, a molecule of water with E = -76.03 hartree. Right, a molecule of ethanol with E = -154.09 hartree. Between them stands a question mark.")
def lower(c):
    page(c, FULL, 2.0)
    assert round(E["cc-pVDZ", "straight"], 2) == -154.09 and round(WATER["cc-pvdz"], 2) == -76.03       # printed in the text
    water = structure("structures/water.yaml")
    for x, mol, xyz, name, e in ((3.4, water, None, "water", WATER["cc-pvdz"]), (10.05, ETHANOL, ethanol(), "ethanol", E["cc-pVDZ", "straight"])):
        card(c, x - 2.7, 0.3, x + 2.7, 4.8, color=HYBRID, width=0.9)
        middle(c, mol, turn=15, tilt=20, scale=0.62, at=(x, 3.1), xyz=xyz)
        lines(c, x, 1.45, name, f"$E = {e:.2f}\\,E_\\mathrm{{h}}$", step=0.55)
    lines(c, 6.725, 2.75, "?", color=HYBRID)
