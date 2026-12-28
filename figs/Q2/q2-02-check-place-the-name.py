"""Q2, Chapter 2, fig:lev-place. Six names and an empty map with six places."""
from _q2_02 import BACK, FULL, INK, STRUT, card, figure, page, tint

NAMES = ("CCSD(T)/cc-pVDZ", "HF/cc-pVQZ", "MP2/cc-pVQZ", "HF/STO-3G", "CCSD(T)/STO-3G", "MP2/cc-pVDZ")
PLACES = {"A": (0, 0), "B": (2, 0), "C": (1, 1), "D": (2, 1), "E": (0, 2), "F": (1, 2)}


@figure("q2-02-check-place-the-name", size=(5.0, 2.5), kind="drawing",
        alt="On the left a list of six names: CCSD(T)/cc-pVDZ, HF/cc-pVQZ, MP2/cc-pVQZ, HF/STO-3G, CCSD(T)/STO-3G, MP2/cc-pVDZ. On the right an empty map with 7, 24 and 115 functions to the right "
            "and one determinant, pairs, and pairs with triples upwards. Six places have the letters A to F, and the corner at the top on the right is empty.")
def place(c):
    page(c, 5.0, 2.5)
    for i, w in enumerate(NAMES):
        card(c, 0.15, 5.2 - 0.85 * i, 3.55, 5.85 - 0.85 * i, color=INK)
        c.text((1.85, 5.52 - 0.85 * i), STRUT + w)
    x0, y0 = 6.75, 1.2
    c.polygon([(x0, y0), (12.4, y0), (12.4, 5.75), (x0, 5.75)], color=None, fill=tint("#0369A1", 0.95), layer=BACK)
    c.arrow((x0, y0), (12.55, y0), color=INK, width=1.3)
    c.arrow((x0, y0), (x0, 5.95), color=INK, width=1.3)
    xs, ys = [7.75, 9.6, 11.45], [1.95, 3.45, 4.95]
    for x, w in zip(xs, ("7", "24", "115"), strict=True):
        c.text((x, 0.82), STRUT + w)
    c.text((9.6, 0.32), STRUT + "functions for water", color="muted")
    for y, w in zip(ys, (("one", "determinant"), ("each pair",), ("pairs and", "triples")), strict=True):
        for i, v in enumerate(w):
            c.text((x0 - 0.15, y + 0.21 * (len(w) - 1) - 0.42 * i), STRUT + v, pos="left", gap=0)
    for k, (i, j) in PLACES.items():
        c.circle((xs[i], ys[j]), 0.36, color=INK, fill="white", width=1.1)
        c.text((xs[i], ys[j]), STRUT + k)
