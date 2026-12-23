"""S15, Chapter 11, fig:bur-check-sum. A sum for the reader to check. One line is wrong on purpose, and the solutions say which."""

from _s15 import page, table

from chb.figlib import FULL, figure

assert f"{12.0 * 0.100:.2f} {1.20 / 0.0150:.0f} {0.0120 * 0.100 / 0.0150:.4f}" == "1.20 80 0.0800"


@figure("s15-11-check-sum", size=(FULL, 1.8), kind="drawing",
        alt="A table with four lines and the columns what, how, number and unit. NaOH that has run out, read on the scale, 12.0, mL. NaOH in moles, 12.0 times 0.100, 1.20, mol. HCl in moles, one for one, 1.20, mol. HCl in each litre, 1.20 divided by 0.0150, 80, mol/L.")
def f(c):
    page(c, FULL, 1.8)
    rows = [["NaOH that has run out", "read on the scale", "12.0", "mL"], ["NaOH in moles", r"12.0 $\times$ 0.100", "1.20", "mol"],
            ["HCl in moles", "one for one", "1.20", "mol"], ["HCl in each litre", "1.20, divided by 0.0150", "80", "mol/L"]]
    table(c, 0.1, 4.45, [4.1, 5.2, 2.2, 1.76], rows, heads=["what", "how", "number", "unit"], high=0.92, head=0.62)
