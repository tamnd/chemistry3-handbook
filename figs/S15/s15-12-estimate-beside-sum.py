"""S15, Chapter 12, fig:sig-estimate-beside-sum. Five sums with an estimate and the result of the calculator."""

from _s15 import page, table
from _s15_12 import N_A, gas

from chb.figlib import FULL, figure

assert f"{gas(5.0):.1f} {10.0 / 58.44:.3f} {1000 / 18.02:.1f} {0.430 / 26.98:.4f} {0.5 / 24.8 * N_A:.1e}" == "2.6 0.171 55.5 0.0159 1.2e+22"
assert f"{10 / 60:.2f} {1000 / 20:.0f} {0.4 / 30:.3f} {0.5 / 25 * 6e23:.1e}" == "0.17 50 0.013 1.2e+22"
ROWS = [[r"CO$_2$ from 5.0 g of baking soda", r"$5 \div 2 = 2.5\ \mathrm{g}$", "2.6 g"], ["10.0 g of table salt", r"$10 \div 60 = 0.17\ \mathrm{mol}$", "0.171 mol"],
        ["1000 g of water", r"$1000 \div 20 = 50\ \mathrm{mol}$", "55.5 mol"], ["0.430 g of aluminium", r"$0.4 \div 30 = 0.013\ \mathrm{mol}$", "0.0159 mol"],
        ["molecules in 0.5 L of breath", r"$\tfrac{0.5}{25} \times 6 \times 10^{23} = 1.2 \times 10^{22}$", r"$1.2 \times 10^{22}$"]]


@figure("s15-12-estimate-beside-sum", size=(FULL, 2.2), kind="drawing",
        alt=("A table with five rows. Carbon dioxide from 5.0 g of soda: 2.5 g and 2.6 g. 10.0 g of table salt: 0.17 mol and 0.171 mol. 1000 "
             "g of water: 50 mol and 55.5 mol. 0.430 g of aluminium: 0.013 mol and 0.0159 mol. Molecules in 0.5 L of breath: 1.2 times ten "
             "to the 22 in both columns."))
def draw(c):
    page(c, FULL, 2.2)
    table(c, 0.1, 5.4, (4.9, 5.2, 3.1), ROWS, heads=("sum", "in the head", "calculator"), high=0.9, head=0.65)
