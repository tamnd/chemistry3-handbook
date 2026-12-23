"""S15, Chapter 11, fig:bur-sum-in-four-lines. The sum of ex:bur-hydrochloric as a table."""

from _s15 import page, table
from _s15_11 import ACID_ML, BASE, BASE_ML

from chb.figlib import FULL, figure

N = BASE_ML / 1000 * BASE
C = N / (ACID_ML / 1000)
assert f"{N:.5f} {C:.4f}" == "0.00175 0.0875"


@figure("s15-11-sum-in-four-lines", size=(FULL, 1.8), kind="drawing",
        alt="A table with four lines and the columns what, how, number and unit. NaOH that has run out, 17.5 mL divided by 1000, 0.0175, L. NaOH in moles, 0.0175 times 0.100, 0.00175, mol. HCl in moles, one for one, 0.00175, mol. HCl in each litre, 0.00175 divided by 0.0200, 0.0875, mol/L.")
def f(c):
    page(c, FULL, 1.8)
    rows = [["NaOH that has run out", "17.5 mL, divided by 1000", "0.0175", "L"], ["NaOH in moles", r"0.0175 $\times$ 0.100", f"{N:.5f}", "mol"],
            ["HCl in moles", "one for one", f"{N:.5f}", "mol"], ["HCl in each litre", "0.00175, divided by 0.0200", f"{C:.4f}", "mol/L"]]
    table(c, 0.1, 4.45, [4.1, 5.2, 2.2, 1.76], rows, heads=["what", "how", "number", "unit"], high=0.92, head=0.62)
