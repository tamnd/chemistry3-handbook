"""T4, Chapter 6, Section 6. The account of one tonne of sulfuric acid."""

from _t4_06 import ACID, FULL, chimney, figure, molar, page, tonne

H = 1.6
N = 1000 / ACID
X = 0.998
SULFUR, OXYGEN, WATER = N * molar("S") / X, 1.5 * N * molar("O2"), N * molar("H2O")
assert (round(SULFUR), round(OXYGEN), round(WATER), round(chimney(X), 1)) == (328, 489, 184, 1.3)


@figure("t4-06-one-tonne-of-acid", size=(FULL, H), kind="graph",
        alt="A box with the account of one tonne of sulfuric acid. In: 0.33 tonnes of sulfur, 0.49 tonnes of oxygen from the air, 0.18 tonnes of water. Out with it: 1.3 kilograms of sulfur dioxide. Heat: 5.4 gigajoules are set free.")
def way(c):
    page(c, FULL, H)
    tonne(c, 6.73, 3.95, "sulfuric acid", goes_in=[("sulfur", "0.33 t"), ("oxygen from the air", "0.49 t"), ("water", "0.18 t")], out=[("sulfur dioxide", "1.3 kg")], heat="5.4 GJ are set free", source="computed", w=8.0)
