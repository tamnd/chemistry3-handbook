"""P2, Chapter 8, fig:pro-chloro-ethanoic. Four acids with 0, 1, 2 and 3 Cl atoms beside the acid group, and their pKa."""

from _p2_08 import PKA

from chb.figlib import FULL, figure, molecules

# iupac2026; it gives 1.35 and 0.51 as approximate
ROWS = (("ethanoic-acid", PKA["CH3COOH"]), ("chloroethanoic-acid", PKA["CH2ClCOOH"]), ("dichloroethanoic-acid", 1.35),
        ("trichloroethanoic-acid", PKA["CCl3COOH"]))


@figure("p2-08-chloro-ethanoic", size=(FULL, 1.7), kind="structure",
        alt="Four structural formulas in a row. Ethanoic acid with a CH3 group has pKa 4.76. With one Cl atom in place "
            "of one H atom it has 2.87, with two 1.35 and with three 0.51. The "
            "acid constant is 78, 2,600 and 18,000 times larger than that of ethanoic acid.")
def chloro_ethanoic(c):
    c.fixed = 1.0
    for k, (name, pk) in enumerate(ROWS):
        x, mol = 3.2 * k, molecules.structure(f"structures/{name}.yaml")
        assert mol.counts.get("Cl", 0) == k and mol.counts["H"] == 4 - k
        lit = [i + 1 for i, a in enumerate(mol.atoms) if a.symbol == "Cl"]
        d = molecules._place(c, x, 0, lambda cc, p, mol=mol, lit=lit: molecules.skeletal(
            cc, mol, at=p, bond=0.9, letters="all", highlight=lit))
        x = (d.box[0] + d.box[2]) / 2
        c.label((x, -1.95), f"\\mathrm{{p}}K_\\mathrm{{a}} = {pk:.2f}", pos="center")
        times = 10 ** (PKA["CH3COOH"] - pk)
        words = {0: "1", 1: "78", 2: "2,600", 3: "18,000"}[k]
        assert abs(times / float(words.replace(",", "")) - 1) < 0.02
        if k:
            c.text((x, -2.45), words + " times stronger", pos="center", tick=True)
