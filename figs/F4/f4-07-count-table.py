"""F4, Chapter 7, fig:arr-count-table. The outer electrons and the charges before and after the step of a proton."""

from _f4_arrows import outer
from _f4_tags import page

from chb.figlib import FULL, figure, molecules, school, tint
from chb.molecule import molecule

H = 1.55
SIDES = [("before", [("CC(=O)O", r"\mathrm{CH_3COOH}"), ("[OH-]", r"\mathrm{OH^-}")]),
         ("after", [("CC(=O)[O-]", r"\mathrm{CH_3COO^-}"), ("O", r"\mathrm{H_2O}")])]


@figure("f4-07-count-table", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two bars of the same length, 32. Before: acetic acid with 24 outer electrons and the hydroxide ion with 8, charge 0 "
            "and minus 1. After: the acetate ion with 24 and water with 8, charge minus 1 and 0.")
def count_table(c):
    page(c, FULL, H)
    step = molecules.mechanism("mechanisms/ethanoic-acid-hydroxide.yaml")
    unit, x0 = 0.27, 1.55
    c.text((11.95, 3.45), "charge", color="muted")
    for i, (when, two) in enumerate(SIDES):
        y = 2.15 - 1.45 * i
        mols = [molecule({"smiles": s}) for s, _ in two]
        n = [outer(m) for m in mols]
        assert n == [24, 8] and sum(n) == outer(step.states[i].mol)
        total = sum(m.charge for m in mols)
        assert total == step.states[i].mol.charge == -1
        c.text((0.2, y + 0.35), when, pos="right", gap=0, color="muted")
        school.bar(c, n, [str(k) for k in n], at=(x0, y), unit=unit, h=0.7, fills=[tint("accent", 0.82), tint("accent", 0.55)])
        for k, (_, words) in enumerate(two):
            c.label((x0 + unit * (12 if k == 0 else 28), y + 0.98), words, pos="center")
        q = [str(m.charge) if m.charge >= 0 else f"({m.charge})" for m in mols]
        c.label((11.95, y + 0.35), f"{q[0].strip('()')} + {q[1]} = {total}", pos="center")
