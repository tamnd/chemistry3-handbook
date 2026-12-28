"""Q2, Chapter 3, fig:bas-check-settled. Four short tables with invented numbers for the check question."""
from _q2_03 import FULL, figure, page, printed


@figure("q2-03-check-has-it-settled", size=(FULL, 1.75), kind="drawing",
        alt="Four short tables. A, a dipole moment in D: cc-pVDZ 2.05, cc-pVTZ 2.02, cc-pVQZ 2.01. B, a binding energy in kJ/mol: minus 29, minus 25, minus 23. C, a polarizability in cubic ångström: 1.00, 1.20, 1.31. "
            "D, a barrier in kJ/mol: 6-31G 8.0, cc-pVDZ 7.1, def2-SVP 7.1.")
def four(c):
    page(c, FULL, 1.75)
    dz = ("cc-pVDZ", "cc-pVTZ", "cc-pVQZ")
    for k, (head, unit, names, values) in enumerate((("A", "dipole, D", dz, ("2.05", "2.02", "2.01")), ("B", "pair, kJ/mol", dz, ("−29", "−25", "−23")), ("C", "polariz., Å³", dz, ("1.00", "1.20", "1.31")),
                                                     ("D", "barrier, kJ/mol", ("6-31G", "cc-pVDZ", "def2-SVP"), ("8.0", "7.1", "7.1")))):
        c.text((1.65 + 3.4 * k, 3.95), r"\strut " + f"{head}: {unit}")
        printed(c, 0.05 + 3.4 * k, 3.5, (1.85, 1.3), ("set", "result"), list(zip(names, values, strict=True)), step=0.75)
