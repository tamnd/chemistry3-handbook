"""A2, Chapter 9, fig:exh-check-missing. Three invented sheets in heavy water with their formulas and areas."""

from _a2_09 import AXIS, FULL, STRUT, WIDE, Signal, figure, page, proton

SHEETS = (("A", r"C$_2$H$_6$O", ((3.65, 2, ((7.1, 3),)), (1.18, 3, ((7.1, 2),)))),
          ("B", r"C$_3$H$_8$O$_2$", ((3.67, 4, ((6.4, 2),)), (1.80, 2, ((6.4, 4),)))),
          ("C", r"C$_4$H$_8$O$_2$", ((4.14, 2, ((7.1, 3),)), (2.08, 3, ()), (1.24, 3, ((7.1, 2),)))))


@figure("a2-09-check-missing", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Three proton spectra from 4.6 to 0.6 ppm. A, C2H6O, has signals at 3.65 with the area 2 and at 1.18 with the area 3. B, C3H8O2, has signals at "
            "3.67 with the area 4 and at 1.80 with the area 2. C, C4H8O2, has signals at 4.14 with 2, at 2.08 with 3 and at 1.24 with 3.")
def missing(c):
    page(c, FULL, 3.5)
    for k, (name, formula, rows) in enumerate(SHEETS):
        y0 = 1.15 + 2.6 * (2 - k)
        last = k == 2
        s = proton(c, (2.1, WIDE - 0.2, y0, y0 + 2.45), [Signal(*r) for r in rows], 200, 4.6, 0.6, (4, 3, 2, 1) if last else (), top=0.5,
                   axis=AXIS if last else "", mark=False)
        for at, n, _ in rows:
            s.name(at, 0.58, str(n))
        c.text((0.3, y0 + 1.45), STRUT + name, size="large", pos="right", gap=0)
        c.text((0.3, y0 + 0.85), STRUT + formula, pos="right", gap=0)
