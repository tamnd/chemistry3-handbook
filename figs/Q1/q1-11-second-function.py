"""Q1, Chapter 11, fig:pic-second-function. Both electrons in the sum, both in the difference, and the first minus some of the second."""

from _q1_11 import FULL, H2, figure, page, pair, plane, text

H = 2.6
RATIO = H2.mixed(4.0)[1]                                          # ionic over covalent in the best mixture at 4 bohr
SUM, DIFFERENCE, BEST = pair(4.0, 1, 1), pair(4.0, -1, 1), pair(4.0, 1, RATIO)
TOP = SUM(2, 2)
assert BEST(2, 2) < 0.2 * TOP and BEST(2, -2) > 1.2 * TOP and DIFFERENCE(2, -2) < 0


@figure("q1-11-second-function", size=(FULL, H), kind="graph",
        alt="Three square planes at 4 bohr. Left, both electrons in the sum: four full hills of one sign. Middle, both in the difference: full hills at the corners with both electrons at one atom, dashed hills of the other sign at the two corners with one at each. Right, the first minus some of the second: two high hills with one electron at each atom, and the other two corners nearly empty.")
def functions(c):
    page(c, FULL, H)
    for x, a, b, f in ((2.35, "both in the sum", r"$\psi_+(1)\,\psi_+(2)$", SUM), (6.85, "both in the difference", r"$\psi_-(1)\,\psi_-(2)$", DIFFERENCE),
                       (11.35, "first minus some", "of the second", BEST)):
        plane(c, (x, 3.85), 0.4, f, [TOP * v for v in (0.06, 0.14, 0.3, 0.6)], n=100, width=0.8)
        text(c, x, 0.95, a, size="small", gap=0)
        text(c, x, 0.45, b, size="small", gap=0)
