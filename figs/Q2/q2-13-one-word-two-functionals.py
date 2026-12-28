"""Q2, Chapter 13, fig:aga-one-word. The distance between two functionals with one name. Energies in hartree from the tests of Psi4 (dft-b3lyp) and PySCF (test_he.py)."""
from _q2_13 import FULL, HYBRID, INK, figure, frame, lines, page

PAIRS = {2: (-2.9070540942168, -2.89992555753), 9: (-75.974154693676, -75.940741067166), 10: (-76.444577160243, -76.407526614389)}
JUMP = {n: b - a for n, (a, b) in PAIRS.items()}
EACH = JUMP[10] / 10
assert [round(JUMP[n], 4) for n in (2, 9, 10)] == [0.0071, 0.0334, 0.0371] and round(48 * EACH, 2) == 0.18


@figure("q2-13-one-word-two-functionals", size=(FULL, 2.6), kind="graph",
        alt="The distance between the two functionals with the name B3LYP against the number of electrons. Three filled points: helium with 2 electrons at 0.0071 hartree, the ion of water with 9 at 0.0334, water with 10 at 0.0371. A dashed line with the same step for each electron goes on to an open point for alanine with 48 electrons at about 0.18 hartree, which is expected and not computed.")
def chart(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 52), (0, 0.2), (1.9, 1.25, 13.0, 5.75))
    f.axes("", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 0.05, 0.1, 0.15, 0.2), over=0)
    lines(c, 0.2, 6.3, "distance, hartree", pos="right", size="footnotesize")
    lines(c, 7.45, 0.25, "electrons in the molecule", size="footnotesize")
    c.segment(f(0, 0), f(10, 10 * EACH), color=HYBRID, width=1.3)
    c.segment(f(10, 10 * EACH), f(48, 48 * EACH), color=HYBRID, width=1.1, dash="dashed")
    for n, y in JUMP.items():
        c.point(f(n, y), color=HYBRID, r=2.6)
    c.point(f(48, 48 * EACH), color=HYBRID, r=3.0, hollow=True)
    x, y = f(2, JUMP[2])
    lines(c, x + 0.2, y - 0.02, "He", pos="right", size="footnotesize")
    x, y = f(9, JUMP[9])
    lines(c, x - 0.2, y + 0.15, r"$\mathrm{H_2O^+}$", pos="left", size="footnotesize")
    x, y = f(10, JUMP[10])
    lines(c, x + 0.25, y - 0.1, r"$\mathrm{H_2O}$", pos="right", size="footnotesize")
    x, y = f(48, 48 * EACH)
    lines(c, x - 0.35, y + 0.1, "alanine, expected", pos="left", color=INK, size="footnotesize")
