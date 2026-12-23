"""S15, Chapter 4, fig:kar-from-ratio-to-molar-mass. From the density against hydrogen to the molar mass, for three gases."""

from _s15 import MARK, page, table
from _s15_04 import D, MASS

from chb.figlib import FULL, figure

GASES = (("nitrogen", "N2", 13.9), ("oxygen", "O2", 15.9), ("carbon dioxide", "CO2", 21.9))
assert all(abs(D[g] - d) < 0.06 for _, g, d in GASES)


@figure("s15-04-from-ratio-to-molar-mass", size=(0.95 * FULL, 1.45), kind="drawing",
        alt="A table with three gases. Nitrogen: 13.9 times 2.016 g/mol is 28.0 g/mol, and the tiles give 28.02. Oxygen: 15.9 times 2.016 is 32.1, the tiles give 32.00. Carbon dioxide: 21.9 times 2.016 is 44.2, the tiles give 44.01.")
def molar(c):
    page(c, 0.95 * FULL, 1.45)
    rows = [[n, f"{d}", "× 2.016 g/mol", f"{d * 2.016:.1f} g/mol", f"{MASS[g]:.2f} g/mol"] for n, g, d in GASES]
    assert [r[3] for r in rows] == ["28.0 g/mol", "32.1 g/mol", "44.2 g/mol"]
    table(c, 0.2, 3.5, [2.9, 2.2, 2.6, 2.3, 2.4], rows, heads=["gas", r"$\text{against}\ \mathrm{H_2}$", "", "molar mass", "from the tiles"], high=0.8, head=0.65, colours=[None, MARK, None])
