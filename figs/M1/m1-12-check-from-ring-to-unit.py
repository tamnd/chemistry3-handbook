"""M1, Chapter 12, fig:rop-check-unit. Cycloheptene and two units, one of them wrong."""

from _m1_12 import FULL, W, brackets, draw, figure, math, page, panel, shape, words

H = math.sqrt(3) / 2


@figure("m1-12-check-from-ring-to-unit", size=(FULL, 1.45), kind="mechanism",
        alt="Left, a ring of seven carbon atoms with one double bond. A: a unit of seven carbon atoms with a half of a double bond at each end. B: a unit of seven CH2 groups with single bonds only.")
def f(c):
    page(c, FULL, 1.45)
    third = (0.0, 3.2, 8.35, W)
    b, y = 0.6, 1.6
    shape(c, "cycloheptene", 1.6, 1.85, bond=0.68)
    for k, (t, smiles) in enumerate((("A", "[CH2:1]=[CH:2]" + "".join(f"[CH2:{n}]" for n in range(3, 8)) + "[CH:8]=[CH2:9]"),
                                     ("B", "[CH3:1]" + "".join(f"[CH2:{n}]" for n in range(2, 9)) + "[CH3:9]"))):
        a, z = third[k + 1] + 0.05, third[k + 2] - 0.05
        panel(c, a, 0.1, z, 3.6, k=0.95)
        words(c, a + 0.35, 3.2, r"\textbf{" + t + "}")
        _, at = draw(c, smiles, {n: (H * (n - 1), 0.5 * (n % 2)) for n in range(1, 10)}, (a + z) / 2 - 4 * H * b, y + 0.5 * b, bond=b)
        brackets(c, (at(1)[0] + at(2)[0]) / 2, y - 0.45, (at(8)[0] + at(9)[0]) / 2, y + 0.85)
