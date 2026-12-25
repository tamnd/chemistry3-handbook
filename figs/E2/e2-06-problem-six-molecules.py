"""E2, Chapter 6: six molecules as models with the letters of their elements."""

from _e2_06 import FULL, ch, figure, page, words

H = 2.2
OWN = {"N2O": [("N", 0.0, 0.0), ("N", -0.78, 0.0), ("O", 0.78, 0.0)], "CO": [("C", -0.39, 0.0), ("O", 0.39, 0.0)], "N2": [("N", -0.39, 0.0), ("N", 0.39, 0.0)], "O2": [("O", -0.39, 0.0), ("O", 0.39, 0.0)]}


@figure("e2-06-problem-six-molecules", size=(FULL, H), kind="molecule-3d",
        alt="Six molecules in two rows, named a to f: N2, CO, CO2 in a straight line, CH4 with four H around C, O2, and N2O in a straight line with the order N, N, O.")
def draw(c):
    page(c, FULL, H)
    for k, name in enumerate(("N2", "CO", "CO2", "CH4", "O2", "N2O")):
        x, y = 2.2 + 4.5 * (k % 3), 4.15 - 2.75 * (k // 3)
        words(c, x - 1.75, y + 0.75, "abcdef"[k])
        ch.molecule(c, (x, y), name, r=0.42, show="symbol", shapes=OWN if name in OWN else None)
